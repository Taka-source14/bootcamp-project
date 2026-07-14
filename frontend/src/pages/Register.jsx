import { useState } from "react";
import { useAuth } from "../context/AuthContext";
import { useNavigate, Link } from "react-router-dom";
import { User, Mail, Lock, Briefcase, Sparkles, ArrowRight } from "lucide-react";

export default function Register() {
  const [name, setName] = useState("");
  const [role, setRole] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  
  const { register } = useAuth();
  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    setLoading(true);

    try {
      // ÖNEMLİ: Veriyi düz bir nesne olarak gönderiyoruz
      const userData = {
        id: Date.now().toString(),
        name,
        role,
        email,
        password
      };

      const result = await register(userData);
      
      if (result.success) {
        alert("Kayıt başarılı! Şimdi giriş yapabilirsiniz.");
        navigate("/login");
      } else {
        setError(result.message || "Kayıt sırasında bir hata oluştu.");
      }
    } catch (err) {
      setError("Beklenmeyen bir sistem hatası oluştu.");
      console.error("Kayıt hatası:", err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-slate-100 via-blue-50 to-violet-100 p-4">
      <div className="w-full max-w-md bg-white/60 backdrop-blur-xl rounded-3xl p-8 shadow-xl border border-white/50 relative overflow-hidden">
        <div className="absolute top-0 left-0 right-0 h-2 bg-gradient-to-r from-blue-500 to-violet-500" />
        
        <div className="text-center mb-6">
          <div className="inline-flex p-3 rounded-2xl bg-violet-50 text-violet-600 mb-3">
            <Sparkles size={28} />
          </div>
          <h2 className="text-3xl font-bold text-slate-800">Hesap Oluştur</h2>
          <p className="text-slate-500 mt-1.5 text-sm">AI toplantı asistanına hemen katılın.</p>
        </div>

        {error && (
          <div className="bg-red-50 text-red-600 text-xs font-semibold p-3 rounded-xl mb-4 text-center border border-red-100 animate-pulse">
            {error}
          </div>
        )}

        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="text-xs font-semibold text-slate-500 block mb-1 ml-1">AD SOYAD</label>
            <div className="relative">
              <User className="absolute left-3.5 top-1/2 -translate-y-1/2 text-slate-400" size={18} />
              <input 
                type="text" 
                placeholder="Ezgi Berra Demirel" 
                value={name} 
                onChange={e => setName(e.target.value)} 
                className="w-full pl-11 pr-4 py-2.5 rounded-xl border border-slate-200 bg-white/50 focus:outline-none focus:border-blue-500 transition-all text-sm" 
                required 
              />
            </div>
          </div>

          <div>
            <label className="text-xs font-semibold text-slate-500 block mb-1 ml-1">ROL / UNVAN</label>
            <div className="relative">
              <Briefcase className="absolute left-3.5 top-1/2 -translate-y-1/2 text-slate-400" size={18} />
              <input 
                type="text" 
                placeholder="Computer Engineer" 
                value={role} 
                onChange={e => setRole(e.target.value)} 
                className="w-full pl-11 pr-4 py-2.5 rounded-xl border border-slate-200 bg-white/50 focus:outline-none focus:border-blue-500 transition-all text-sm" 
                required 
              />
            </div>
          </div>

          <div>
            <label className="text-xs font-semibold text-slate-500 block mb-1 ml-1">E-POSTA</label>
            <div className="relative">
              <Mail className="absolute left-3.5 top-1/2 -translate-y-1/2 text-slate-400" size={18} />
              <input 
                type="email" 
                placeholder="ornek@eposta.com" 
                value={email} 
                onChange={e => setEmail(e.target.value)} 
                className="w-full pl-11 pr-4 py-2.5 rounded-xl border border-slate-200 bg-white/50 focus:outline-none focus:border-blue-500 transition-all text-sm" 
                required 
              />
            </div>
          </div>

          <div>
            <label className="text-xs font-semibold text-slate-500 block mb-1 ml-1">ŞİFRE</label>
            <div className="relative">
              <Lock className="absolute left-3.5 top-1/2 -translate-y-1/2 text-slate-400" size={18} />
              <input 
                type="password" 
                placeholder="••••••••" 
                value={password} 
                onChange={e => setPassword(e.target.value)} 
                className="w-full pl-11 pr-4 py-2.5 rounded-xl border border-slate-200 bg-white/50 focus:outline-none focus:border-blue-500 transition-all text-sm" 
                required 
              />
            </div>
          </div>

          <button 
            type="submit" 
            disabled={loading}
            className="w-full py-3 rounded-xl bg-gradient-to-r from-blue-600 to-violet-600 text-white font-semibold hover:opacity-95 active:scale-[0.98] transition-all shadow-md flex items-center justify-center gap-2 mt-6 text-sm disabled:opacity-50"
          >
            {loading ? "Kayıt Yapılıyor..." : "Kayıt Ol"}
            {!loading && <ArrowRight size={16} />}
          </button>
        </form>

        <p className="text-xs text-slate-500 text-center mt-6">
          Zaten hesabınız var mı? <Link to="/login" className="text-blue-600 font-bold hover:underline">Giriş Yapın</Link>
        </p>
      </div>
    </div>
  );
}