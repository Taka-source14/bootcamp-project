import { useState } from "react";
import { useAuth } from "../context/AuthContext";
import { useNavigate, Link } from "react-router-dom";
import { Mail, Lock, Sparkles, ArrowRight } from "lucide-react";

export default function Login() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  
  const { login } = useAuth();
  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    setLoading(true);

    try {
      const result = await login(email, password);
      if (result.success) {
        navigate("/");
      } else {
        setError(result.message || "E-posta veya şifre hatalı.");
      }
    } catch (err) {
      setError("Giriş sırasında bir hata oluştu.");
      console.error("Login Error:", err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-slate-100 via-blue-50 to-violet-100 p-4">
      <div className="w-full max-w-md bg-white/60 backdrop-blur-xl rounded-3xl p-8 shadow-xl border border-white/50 relative overflow-hidden">
        {/* Dekoratif Çizgi */}
        <div className="absolute top-0 left-0 right-0 h-2 bg-gradient-to-r from-blue-500 to-violet-500" />
        
        <div className="text-center mb-8">
          <div className="inline-flex p-3 rounded-2xl bg-blue-50 text-blue-600 mb-3">
            <Sparkles size={28} />
          </div>
          <h2 className="text-3xl font-bold text-slate-800">Tekrar Hoş Geldiniz!</h2>
          <p className="text-slate-500 mt-1.5 text-sm">SmartSched ile toplantılarınızı akıllıca planlayın.</p>
        </div>

        {error && (
          <div className="bg-red-50 text-red-600 text-xs font-semibold p-3 rounded-xl mb-4 text-center border border-red-100 animate-pulse">
            {error}
          </div>
        )}

        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="text-xs font-semibold text-slate-500 block mb-1.5 ml-1">E-POSTA</label>
            <div className="relative">
              <Mail className="absolute left-3.5 top-1/2 -translate-y-1/2 text-slate-400" size={18} />
              <input 
                type="email" 
                placeholder="ornek@eposta.com" 
                value={email} 
                onChange={e => setEmail(e.target.value)} 
                className="w-full pl-11 pr-4 py-3 rounded-xl border border-slate-200 bg-white/50 focus:outline-none focus:border-blue-500 transition-all text-sm" 
                required 
              />
            </div>
          </div>

          <div>
            <label className="text-xs font-semibold text-slate-500 block mb-1.5 ml-1">ŞİFRE</label>
            <div className="relative">
              <Lock className="absolute left-3.5 top-1/2 -translate-y-1/2 text-slate-400" size={18} />
              <input 
                type="password" 
                placeholder="••••••••" 
                value={password} 
                onChange={e => setPassword(e.target.value)} 
                className="w-full pl-11 pr-4 py-3 rounded-xl border border-slate-200 bg-white/50 focus:outline-none focus:border-blue-500 transition-all text-sm" 
                required 
              />
            </div>
          </div>

          <button 
            type="submit" 
            disabled={loading}
            className="w-full py-3 rounded-xl bg-gradient-to-r from-blue-600 to-violet-600 text-white font-semibold hover:opacity-95 active:scale-[0.98] transition-all shadow-md flex items-center justify-center gap-2 mt-6 text-sm disabled:opacity-50"
          >
            {loading ? "Giriş Yapılıyor..." : "Giriş Yap"}
            {!loading && <ArrowRight size={16} />}
          </button>
        </form>

        <p className="text-xs text-slate-500 text-center mt-6">
          Hesabınız yok mu? <Link to="/register" className="text-blue-600 font-bold hover:underline">Kayıt Olun</Link>
        </p>
      </div>
    </div>
  );
}