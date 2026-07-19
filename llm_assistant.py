"""
SmartSched - Yapay Zeka & Prompt Modulu
-----------------------------------------
Bu modul, veri katmanindan gelen bos saatleri, ML modelinden gelen katilim
skorunu ve hafiza katmanindaki kisisel kisitlari alarak Gemini uzerinden
dogal dilde bir toplanti davet mesaji uretir.

Kullanim:
    from meeting_message_generator import MeetingMessageGenerator

    generator = MeetingMessageGenerator()
    mesaj = generator.generate(
        meeting_title="Sprint Planlama Toplantisi",
        meeting_time="16 Temmuz 2026 Persembe 15:00",
        attendees=["Dilara", "Ayse", "Mehmet"],
        participation_score=91,
        constraints="Ayse 17:00'den sonra uygun degil. Mehmet sabah saatlerinde uygun degil.",
    )
"""

from __future__ import annotations

import logging
import os
from dataclasses import dataclass, field

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from tenacity import retry, stop_after_attempt, wait_exponential

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger("smartsched.llm")


SYSTEM_PROMPT = """Sen SmartSched isimli akilli toplanti asistanisin.
Gorevin, sana verilen toplanti verilerine dayanarak Turkce, profesyonel
ve samimi bir toplanti davet mesaji yazmaktir.

Kesin kurallar:
1. Sana verilmeyen hicbir tarih, saat veya katilimci uydurma.
2. Kullanicilarin kisisel kisitlarini (staj, ders, uygunsuzluk vb.)
   davet mesajinda ACIKCA belirtme; bu bilgiler sadece saatin neden
   secildigini anlaman icin sana verildi, mesaja yansitma.
3. Mesaj kisa (en fazla 4-5 cumle), anlasilir ve profesyonel bir dille
   yazilmali.
4. Sadece davet mesajinin kendisini dondur; aciklama, baslik veya
   yorum ekleme.
"""

USER_PROMPT_TEMPLATE = """Toplanti basligi: {meeting_title}
Toplanti zamani: {meeting_time}
Katilimcilar: {attendees}
Tahmini katilim skoru: %{participation_score}
Kullanici kisitlari (mesaja yansitma, sadece baglam icin): {constraints}

Yukaridaki bilgilere gore toplanti davet mesajini yaz."""


@dataclass
class MeetingRequest:
    """LLM modulune giden tek bir toplanti davet talebini temsil eder."""

    meeting_title: str
    meeting_time: str
    attendees: list[str] = field(default_factory=list)
    participation_score: float = 0.0
    constraints: str = "Belirtilmemis."

    def __post_init__(self) -> None:
        if not self.meeting_title.strip():
            raise ValueError("meeting_title bos olamaz.")
        if not self.meeting_time.strip():
            raise ValueError("meeting_time bos olamaz.")
        if not self.attendees:
            raise ValueError("attendees listesi en az bir kisi icermeli.")
        if not (0 <= self.participation_score <= 100):
            raise ValueError("participation_score 0-100 araliginda olmali.")


class MeetingMessageGenerator:
    """Gemini uzerinden toplanti davet mesaji ureten servis sinifi."""

    def __init__(
        self,
        model: str = "gemini-2.5-flash",
        temperature: float = 0.3,
        api_key: str | None = None,
    ) -> None:
        self._api_key = api_key or os.getenv("GOOGLE_API_KEY")
        if not self._api_key:
            raise ValueError(
                "GOOGLE_API_KEY bulunamadi. .env dosyani veya ortam "
                "degiskenlerini kontrol et."
            )

        self._llm = ChatGoogleGenerativeAI(
            model=model,
            google_api_key=self._api_key,
            temperature=temperature,
        )
        self._prompt = ChatPromptTemplate.from_messages(
            [
                SystemMessage(content=SYSTEM_PROMPT),
                ("human", USER_PROMPT_TEMPLATE),
            ]
        )
        logger.info("MeetingMessageGenerator baslatildi (model=%s)", model)

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
        reraise=True,
    )
    def _call_llm(self, messages: list) -> str:
        """API cagrisini gecici hatalara karsi (rate limit, timeout vb.)
        3 kez yeniden dener, aralari ustel olarak artirir."""
        response = self._llm.invoke(messages)
        content = getattr(response, "content", None)
        if not content or not str(content).strip():
            raise ValueError("LLM bos yanit dondurdu.")
        return str(content).strip()

    def generate(
        self,
        meeting_title: str,
        meeting_time: str,
        attendees: list[str],
        participation_score: float,
        constraints: str = "Belirtilmemis.",
    ) -> str:
        """Verilen toplanti bilgilerinden davet mesaji uretir.

        Raises:
            ValueError: Girdi verisi gecersizse veya LLM bos yanit
                dondururse.
        """
        request = MeetingRequest(
            meeting_title=meeting_title,
            meeting_time=meeting_time,
            attendees=attendees,
            participation_score=participation_score,
            constraints=constraints,
        )

        messages = self._prompt.format_messages(
            meeting_title=request.meeting_title,
            meeting_time=request.meeting_time,
            attendees=", ".join(request.attendees),
            participation_score=request.participation_score,
            constraints=request.constraints,
        )

        logger.info("Davet mesaji uretiliyor: '%s'", request.meeting_title)
        try:
            message = self._call_llm(messages)
        except Exception:
            logger.exception("LLM cagrisi basarisiz oldu.")
            raise

        logger.info("Davet mesaji basariyla uretildi.")
        return message


def main() -> None:
    generator = MeetingMessageGenerator()

    message = generator.generate(
        meeting_title="Sprint Planlama Toplantisi",
        meeting_time="16 Temmuz 2026 Persembe 15:00",
        attendees=["Dilara", "Ayse", "Mehmet"],
        participation_score=91,
        constraints=(
            "Ayse 17:00'den sonra uygun degil. "
            "Mehmet sabah saatlerinde uygun degil."
        ),
    )

    print("\n--- Uretilen Davet Mesaji ---\n")
    print(message)


if __name__ == "__main__":
    main()
