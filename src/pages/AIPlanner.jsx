import { useState, useEffect } from "react";
import {
    Bot,
    Users,
    CalendarDays,
    Sparkles,
    UserPlus,
} from "lucide-react";
import { teamMembers } from "../data/mockData";

export default function AIPlanner() {
    const [members, setMembers] = useState(() => {
        const savedMembers = localStorage.getItem("ai_planner_team");
        return savedMembers ? JSON.parse(savedMembers) : teamMembers;
    });

    const [selectedParticipants, setSelectedParticipants] = useState([]);
    const [newMemberName, setNewMemberName] = useState("");
    const [newMemberRole, setNewMemberRole] = useState("");
    const [duration, setDuration] = useState(30);

    useEffect(() => {
        localStorage.setItem("ai_planner_team", JSON.stringify(members));
    }, [members]);

    const handleAddMember = (e) => {
        e.preventDefault();
        if (!newMemberName.trim()) return;
        const newMember = {
            id: Date.now().toString(),
            name: newMemberName,
            role: newMemberRole || "Üye",
        };
        setMembers([...members, newMember]);
        setNewMemberName("");
        setNewMemberRole("");
    };

    const handleToggleParticipant = (memberId) => {
        if (selectedParticipants.includes(memberId)) {
            setSelectedParticipants(selectedParticipants.filter(id => id !== memberId));
        } else {
            setSelectedParticipants([...selectedParticipants, memberId]);
        }
    };

    const handleDeleteMember = (memberId, e) => {
        e.preventDefault();
        e.stopPropagation();
        setSelectedParticipants(selectedParticipants.filter(id => id !== memberId));
        setMembers(members.filter(m => m.id !== memberId));
    };

    return (
        <main className="min-h-screen p-8 bg-gradient-to-br from-slate-100 via-blue-50 to-violet-100">
            {/* Başlık */}
            <div className="mb-8">
                <h1 className="text-4xl font-bold text-slate-800 flex items-center gap-3">
                    <Bot className="text-blue-600" size={38} />
                    AI Planner
                </h1>
                <p className="text-slate-500 mt-2">
                    Yapay zeka ile en uygun toplantı zamanını planlayın.
                </p>
            </div>

            <div className="grid grid-cols-3 gap-8">
                {/* SOL TARAF */}
                <div className="col-span-2">
                    <div className="bg-white/60 backdrop-blur-xl rounded-3xl border border-white/50 shadow-xl p-8">
                        <h2 className="text-2xl font-bold mb-6">Yeni Toplantı</h2>

                        {/* Tüm form elemanlarını içeren ve eşit boşluk bırakan kapsayıcı */}
                        <div className="space-y-6">
                            {/* Başlık */}
                            <div>
                                <label className="font-medium block mb-2 text-lg">Toplantı Başlığı</label>
                                <input
                                    className="w-full rounded-xl border border-slate-200 p-3 bg-white/70 focus:outline-none focus:ring-2 focus:ring-blue-500"
                                    placeholder="Sprint Planning"
                                />
                            </div>

                            {/* Katılımcılar */}
                            <div>
                                <label className="font-medium flex items-center gap-2 mb-2 text-lg">
                                    <Users size={18} />
                                    Katılımcılar ({selectedParticipants.length} seçildi)
                                </label>
                                
                                <form onSubmit={handleAddMember} className="flex gap-2">
                                    <input
                                        type="text"
                                        placeholder="Yeni Çalışan Adı"
                                        value={newMemberName}
                                        onChange={(e) => setNewMemberName(e.target.value)}
                                        className="flex-1 rounded-xl border border-slate-200 px-3 py-2 text-sm bg-white/80"
                                    />
                                    <input
                                        type="text"
                                        placeholder="Rolü"
                                        value={newMemberRole}
                                        onChange={(e) => setNewMemberRole(e.target.value)}
                                        className="w-1/4 rounded-xl border border-slate-200 px-3 py-2 text-sm bg-white/80"
                                    />
                                    <button type="submit" className="bg-blue-600 text-white px-4 py-2 rounded-xl text-sm font-semibold flex items-center gap-1 hover:bg-blue-700">
                                        <UserPlus size={16} /> Ekle
                                    </button>
                                </form>

                                <div className="grid grid-cols-2 gap-3 mt-4 max-h-48 overflow-y-auto pr-2">
                                    {members.map((member) => (
                                        <label key={member.id} className={`flex items-center justify-between p-3 border rounded-xl cursor-pointer ${selectedParticipants.includes(member.id) ? "bg-blue-50 border-blue-400" : "bg-white/50 border-slate-200"}`}>
                                            <div className="flex items-center gap-3">
                                                <input type="checkbox" checked={selectedParticipants.includes(member.id)} onChange={() => handleToggleParticipant(member.id)} className="w-5 h-5 accent-blue-600" />
                                                <div className="flex flex-col">
                                                    <span className="text-sm font-semibold text-slate-700">{member.name}</span>
                                                    <span className="text-xs text-slate-400">{member.role}</span>
                                                </div>
                                            </div>
                                            <button onClick={(e) => handleDeleteMember(member.id, e)} className="text-slate-400 hover:text-red-500">✕</button>
                                        </label>
                                    ))}
                                </div>
                            </div>

                            {/* Süre */}
                            <div>
                                <label className="font-medium block mb-2 text-lg">Süre</label>
                                <div className="flex gap-3">
                                    {[30, 60, 90, 120].map((time) => (
                                        <button key={time} type="button" onClick={() => setDuration(time)} 
                                            className={`px-5 py-2 rounded-xl border transition ${duration === time ? "bg-blue-600 text-white border-blue-600" : "bg-white border-slate-200 hover:bg-blue-50"}`}>
                                            {time} dk
                                        </button>
                                    ))}
                                </div>
                            </div>

                            {/* Tarih */}
                            <div>
                                <label className="font-medium flex items-center gap-2 mb-2 text-lg">
                                    <CalendarDays size={18} /> Tarih Aralığı
                                </label>
                                <div className="grid grid-cols-2 gap-4">
                                    <input type="date" className="rounded-xl border border-slate-200 p-3 bg-white/70" />
                                    <input type="date" className="rounded-xl border border-slate-200 p-3 bg-white/70" />
                                </div>
                            </div>

                            <button className="w-full py-4 rounded-2xl bg-gradient-to-r from-blue-600 to-violet-600 text-white font-bold text-lg hover:scale-[1.02] transition">
                                🤖 AI Plan Oluştur
                            </button>
                        </div>
                    </div>
                </div>

                {/* SAĞ TARAF */}
                <div>
                    <div className="bg-white/60 backdrop-blur-xl rounded-3xl border border-white/50 shadow-xl p-8 h-full">
                        <div className="flex items-center gap-3 mb-6">
                            <Sparkles className="text-blue-600" size={28} />
                            <h2 className="text-2xl font-bold">AI Analizi</h2>
                        </div>
                        <div className="flex flex-col items-center justify-center h-[500px] text-center text-slate-400">
                            <Bot size={70} className="mb-6 opacity-50" />
                            <p>Henüz analiz yapılmadı.</p>
                        </div>
                    </div>
                </div>
            </div>
        </main>
    );
}