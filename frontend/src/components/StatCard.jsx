import { TrendingUp } from "lucide-react";

export default function StatCard({
  title,
  value,
  subtitle,
  icon: Icon,
}) {
  return (
    <div className="bg-white rounded-2xl border border-slate-200 p-6 shadow-sm hover:shadow-lg transition-all duration-300">

      <div className="flex justify-between items-start">

        <div>

          <p className="text-slate-500 text-sm">
            {title}
          </p>

          <h2 className="text-4xl font-bold text-slate-800 mt-3">
            {value}
          </h2>

        </div>

        <div className="w-12 h-12 rounded-xl bg-blue-50 flex items-center justify-center">

          <Icon size={24} className="text-blue-600"/>

        </div>

      </div>

      <div className="flex items-center gap-2 mt-6">

        <TrendingUp
          size={16}
          className="text-green-500"
        />

        <span className="text-sm text-green-600">

          {subtitle}

        </span>

      </div>

    </div>
  );
}