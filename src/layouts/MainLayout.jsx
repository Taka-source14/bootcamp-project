import { Outlet } from "react-router-dom"; // 1. Burayı ekle
import Sidebar from "../components/Sidebar";
import Navbar from "../components/Navbar";

export default function MainLayout() { // 2. { children } kısmını kaldır
  return (
    <div className="flex min-h-screen bg-slate-50">
      <Sidebar />

      <div className="flex-1">
        <Navbar />
        <Outlet /> {/* 3. children yerine Outlet buraya gelsin */}
      </div>
    </div>
  );
}