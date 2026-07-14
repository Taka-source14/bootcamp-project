import { Routes, Route, Navigate } from "react-router-dom";
import MainLayout from "../layouts/MainLayout";
import Dashboard from "../pages/Dashboard";
import Calendar from "../pages/Calendar";
import AIPlanner from "../pages/AIPlanner";
import UserProfile from "../pages/UserProfile";
import Login from "../pages/Login";
import Register from "../pages/Register";

export default function AppRoutes() {
  return (
    <Routes>
      {/* 🟢 Herkese Açık Rotalar */}
      <Route path="/login" element={<Login />} />
      <Route path="/register" element={<Register />} />

      {/* 🔵 Ana Rotalar (Artık korumasız, doğrudan MainLayout üzerinden erişilebilir) */}
      <Route path="/" element={<MainLayout />}>
        <Route index element={<Dashboard />} />
        <Route path="calendar" element={<Calendar />} />
        <Route path="planner" element={<AIPlanner />} />        
        <Route path="settings" element={<UserProfile />} />
      </Route>

      {/* Tanımlanmayan tüm istekleri ana sayfaya yönlendir */}
      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
}