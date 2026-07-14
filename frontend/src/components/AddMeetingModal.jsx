import { useState } from "react";
import { Sparkles, X } from "lucide-react";
import { teamMembers } from "../data/mockData";

export default function AddMeetingModal({
  open,
  onClose,
  setMeetings,
}) {
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [date, setDate] = useState("");
  const [time, setTime] = useState("");
  const [duration, setDuration] = useState("60");

  if (!open) return null;
console.log(teamMembers);
  const handleSave = () => { 
    if (!title || !date || !time) {
      alert("Lütfen zorunlu alanları doldurun.");
      return;
    }

    const start = `${date}T${time}:00`;

    const endDate = new Date(start);
    endDate.setMinutes(endDate.getMinutes() + Number(duration));

    const newMeeting = {
      id: Date.now(),
      title,
      start,
      end: endDate.toISOString(),
      description,
      attendees: 0,
      room: "Belirlenmedi",
      status: "pending",
      aiScore: 0,
      color: "#2563eb",
    };

    setMeetings((prev) => [...prev, newMeeting]);

    setTitle("");
    setDescription("");
    setDate("");
    setTime("");
    setDuration("60");

    onClose();
  };

  return (
    <div className="fixed inset-0 bg-black/30 flex justify-end z-50">
      <div className="w-[500px] h-full bg-white shadow-2xl p-8 overflow-y-auto">

        {/* Header */}
        <div className="flex justify-between items-center mb-8">
          <h2 className="text-3xl font-bold text-slate-800">
            Yeni Toplantı
          </h2>

          <button onClick={onClose}>
            <X />
          </button>
        </div>

        {/* Toplantı Adı */}
        <div className="mb-5">
          <label className="block mb-2 font-medium">
            Toplantı Adı
          </label>

          <input
            className="w-full border rounded-xl p-3"
            placeholder="AI Sprint Planning"
            value={title}
            onChange={(e) => setTitle(e.target.value)}
          />
        </div>

        {/* Açıklama */}
        <div className="mb-5">
          <label className="block mb-2 font-medium">
            Açıklama
          </label>

          <textarea
            rows={4}
            className="w-full border rounded-xl p-3"
            placeholder="Toplantı hakkında kısa bilgi..."
            value={description}
            onChange={(e) => setDescription(e.target.value)}
          />
        </div>

        {/* Tarih */}
        <div className="mb-5">
          <label className="block mb-2 font-medium">
            Tarih
          </label>

         <input
  type="date"
  className="w-full border rounded-xl p-3"
  value={date}
  onChange={(e) => {
    console.log("DATE:", e.target.value);
    setDate(e.target.value);
  }}
/>
        </div>

        {/* Saat */}
        <div className="mb-5">
          <label className="block mb-2 font-medium">
            Saat
          </label>

          <input
  type="time"
  className="w-full border rounded-xl p-3"
  value={time}
  onChange={(e) => {
    console.log("TIME:", e.target.value);
    setTime(e.target.value);
  }}
/>
        </div>

        {/* Süre */}
        <div className="mb-8">
          <label className="block mb-2 font-medium">
            Süre
          </label>

         <select
  className="w-full border rounded-xl p-3"
  value={duration}
  onChange={(e) => {
    console.log("Duration:", e.target.value);
    setDuration(e.target.value);
  }}
>
            <option value="30">30 Dakika</option>
            <option value="60">1 Saat</option>
            <option value="90">1.5 Saat</option>
            <option value="120">2 Saat</option>
          </select>
        </div>

        <div className="mb-8">
  <h3 className="font-semibold text-lg mb-3">
    Katılımcılar
  </h3>

  <div className="space-y-3">
    {teamMembers.map((member) => (
      <label
        key={member.id}
        className="
          flex items-center justify-between
          rounded-xl
          border
          border-slate-200
          p-3
          hover:bg-slate-50
          cursor-pointer
        "
      >
        <div>
          <p className="font-medium">
            {member.name}
          </p>

          <p className="text-sm text-slate-500">
            {member.role}
          </p>
        </div>

        <input
  type="checkbox"
  className="w-5 h-5 accent-blue-600"
/>
      </label>
    ))}
  </div>
</div>

        {/* AI Kartı */}
        <div className="bg-blue-50 border border-blue-200 rounded-xl p-5 mb-8">
          <div className="flex items-center gap-2 mb-3">
            <Sparkles className="text-blue-600" />

            <h3 className="font-semibold">
              AI Önerisi
            </h3>
          </div>

          <p className="text-sm text-slate-600 mb-4">
            Katılımcıların uygunluğunu analiz ederek en iyi zamanı öner.
          </p>

          <button className="w-full bg-blue-600 hover:bg-blue-700 text-white rounded-xl py-3">
            AI ile En Uygun Saati Bul
          </button>
        </div>

        {/* Butonlar */}
        <div className="flex gap-4">
          <button
            onClick={onClose}
            className="flex-1 border rounded-xl py-3"
          >
            İptal
          </button>

          <button
            onClick={handleSave}
            className="flex-1 bg-blue-600 hover:bg-blue-700 text-white rounded-xl py-3"
          >
            Kaydet
          </button>
        </div>

      </div>
    </div>
  );
}