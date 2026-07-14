import {
  CalendarCheck,
  Users,
  Bot,
  Clock3,
} from "lucide-react";

import { useAuth } from "../context/AuthContext"; // AuthContext bağlantısını ekledik

import StatCard from "../components/StatCard";
import MeetingList from "../components/MeetingList";
import AIRecommendation from "../components/AIRecommendation";
import WeeklyActivity from "../components/WeeklyActivity";

export default function Dashboard() {
  // Giriş yapan güncel kullanıcıyı çekiyoruz
  const { user } = useAuth(); 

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
      {/* Sayfa Başlığı */}
      <section className="mb-10">
        <h1 className="text-3xl font-extrabold text-slate-800 tracking-tight">
          Hoş Geldiniz, <span className="bg-gradient-to-r from-blue-600 to-violet-600 bg-clip-text text-transparent">{user?.name || "Kullanıcı"}</span> 👋
        </h1>
        {user?.role && (
          <p className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-semibold bg-violet-50 text-violet-600 border border-violet-100 mt-2">
            {user.role}
          </p>
        )}

        <p className="mt-3 text-slate-500">
          Toplantılarınızı, AI önerilerinizi ve haftalık aktivitelerinizi buradan takip edebilirsiniz.
        </p>
      </section>

      {/* İstatistik Kartları */}
      <section className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-6">
        <StatCard
          title="Toplam Toplantı"
          value="25"
          subtitle="+3 bu hafta"
          icon={CalendarCheck}
        />

        <StatCard
          title="Katılım Oranı"
          value="%91"
          subtitle="%4 artış"
          icon={Users}
        />

        <StatCard
          title="AI Başarı Skoru"
          value="%96"
          subtitle="Harika gidiyor"
          icon={Bot}
        />

        <StatCard
          title="Bu Hafta"
          value="8"
          subtitle="Planlanan toplantı"
          icon={Clock3}
        />
      </section>

      {/* Toplantılar + AI */}
      <section className="grid grid-cols-1 xl:grid-cols-3 gap-6 mt-8">
        <div className="xl:col-span-2">
          <MeetingList />
        </div>

        <AIRecommendation />
      </section>

      {/* Haftalık Aktivite + Hızlı İşlemler */}
      <section className="grid grid-cols-1 xl:grid-cols-3 gap-6 mt-8">
        <div className="xl:col-span-2">
          <WeeklyActivity />
        </div>

      </section>
    </main>
  );
}