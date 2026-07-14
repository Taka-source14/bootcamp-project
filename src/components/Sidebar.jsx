import { NavLink } from "react-router-dom";
import {
  LayoutDashboard,
  CalendarDays,
  Bot,
} from "lucide-react";

const menuItems = [
  {
    title: "Dashboard",
    path: "/",
    icon: LayoutDashboard,
  },
  {
    title: "Calendar",
    path: "/calendar",
    icon: CalendarDays,
  },
  {
    title: "AI Planner",
    path: "/planner",
    icon: Bot,
  },
];

export default function Sidebar() {
  return (
    <aside className="w-72 h-screen bg-white/60 backdrop-blur-xl border-r border-white/40 flex flex-col">

      {/* Logo */}
      <div className="px-8 py-8 border-b border-white/40">

        <h1 className="text-3xl font-bold bg-gradient-to-r from-blue-600 to-violet-600 bg-clip-text text-transparent">
          SmartSched
        </h1>

        <p className="text-sm text-slate-500 mt-2">
          AI Meeting Assistant
        </p>

      </div>

      {/* Menü */}
      <nav className="flex-1 px-5 py-8 space-y-3">

        {menuItems.map((item) => {
          const Icon = item.icon;

          return (
            <NavLink
              key={item.title}
              to={item.path}
              className={({ isActive }) =>
                `
                flex
                items-center
                gap-4
                px-5
                py-4
                rounded-2xl
                transition-all
                duration-300

                ${
                  isActive
                    ? "bg-gradient-to-r from-blue-600 to-violet-600 text-white shadow-lg scale-[1.02]"
                    : "text-slate-600 hover:bg-white/70 hover:backdrop-blur-xl hover:shadow-md"
                }
                `
              }
            >
              <Icon size={22} />
              <span className="font-medium">
                {item.title}
              </span>
            </NavLink>
          );
        })}

      </nav>

    

    </aside>
  );
}