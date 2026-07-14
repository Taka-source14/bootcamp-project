import { useState } from "react";
import { Plus } from "lucide-react";

import CalendarView from "../components/CalendarView";
import AddMeetingModal from "../components/AddMeetingModal";
import { meetings as initialMeetings } from "../data/mockData";

export default function Calendar() {
  const [openModal, setOpenModal] = useState(false);
  const [meetings, setMeetings] = useState(initialMeetings);

  return (
    <main
      className="
        min-h-screen
        p-8
        bg-gradient-to-br
        from-slate-100
        via-blue-50
        to-violet-100
      "
    >
      {/* Üst Alan */}
      <div className="flex items-center justify-between mb-8">
        <div>
          {/* Başlık Navbar'da olduğu için sadece açıklama bırakıyoruz */}
          <p className="text-slate-500 text-lg">
            Toplantılarınızı yönetin ve AI ile yeni etkinlikler planlayın.
          </p>
        </div>

        <button
          onClick={() => setOpenModal(true)}
          className="
            flex items-center gap-2
            px-6 py-3
            rounded-2xl
            bg-blue-600
            text-white
            hover:bg-blue-700
            transition-all
            shadow-lg
            hover:scale-105
          "
        >
          <Plus size={20} />
          Yeni Toplantı
        </button>
      </div>

      <div className="grid grid-cols-1 xl:grid-cols-3 gap-6">

        {/* Takvim */}
        <div
          className="
            xl:col-span-2
            rounded-3xl
            bg-white/60
            backdrop-blur-xl
            border border-white/40
            shadow-xl
            p-6
          "
        >
          <h2 className="text-2xl font-bold text-slate-800 mb-6">
            📅 Takvim
          </h2>

          <CalendarView meetings={meetings} />
        </div>

        {/* Sağ Panel */}
        <div className="space-y-6">

          {/* Toplantılar */}
          <div
            className="
              rounded-3xl
              bg-white/60
              backdrop-blur-xl
              border border-white/40
              shadow-xl
              p-6
            "
          >
            <h2 className="text-xl font-bold text-slate-800 mb-5">
              Yaklaşan Toplantılar
            </h2>

            {meetings.length === 0 ? (
              <p className="text-slate-500">
                Henüz toplantı bulunmuyor.
              </p>
            ) : (
              <div className="space-y-3">
                {meetings.map((meeting) => (
                  <div
                    key={meeting.id}
                    className="
                      rounded-2xl
                      bg-white/70
                      border border-white/50
                      backdrop-blur-md
                      p-4
                      hover:scale-[1.02]
                      transition-all
                    "
                  >
                    <h3 className="font-semibold text-slate-800">
                      {meeting.title}
                    </h3>

                    <p className="text-sm text-slate-500 mt-1">
                      {meeting.start.replace("T", " ").slice(0, 16)}
                    </p>

                    <div className="mt-3">
                      <span
                        className="
                          text-xs
                          bg-blue-100
                          text-blue-700
                          px-3
                          py-1
                          rounded-full
                        "
                      >
                        AI Skoru {meeting.aiScore}
                      </span>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>

          {/* AI Kartı */}
          <div
            className="
              rounded-3xl
              bg-gradient-to-br
              from-blue-500/15
              via-violet-500/10
              to-white/40
              backdrop-blur-xl
              border border-white/40
              shadow-xl
              p-6
            "
          >
            <h2 className="text-xl font-bold mb-4">
              🤖 AI Önerisi
            </h2>

            <p className="text-slate-600 leading-7">
              Yapay zekâ, ekip üyelerinin uygunluk durumunu analiz ederek en verimli toplantı saatlerini önerebilir.
            </p>

            <button
              className="
                mt-6
                w-full
                rounded-2xl
                bg-gradient-to-r
                from-blue-600
                to-violet-600
                py-3
                font-semibold
                text-white
                shadow-lg
                transition-all
                hover:scale-105
              "
            >
              AI Önerisi Oluştur
            </button>
          </div>

        </div>
      </div>

      <AddMeetingModal
        open={openModal}
        onClose={() => setOpenModal(false)}
        setMeetings={setMeetings}
      />
    </main>
  );
}