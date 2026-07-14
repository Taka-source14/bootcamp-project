import { Sparkles } from "lucide-react";

export default function AIRecommendation() {
  return (
    <div className="bg-white rounded-2xl border border-slate-200 shadow-sm p-6">

      <div className="flex items-center gap-2 mb-6">

        <Sparkles className="text-blue-600" />

        <h2 className="text-xl font-bold">
          AI Önerisi
        </h2>

      </div>

      <div className="space-y-4">

        <div>

          <p className="text-slate-500">
            En uygun toplantı
          </p>

          <h3 className="text-2xl font-bold mt-2">
            Perşembe 16:00
          </h3>

        </div>

        <div>

          <p className="text-slate-500">
            Katılım Tahmini
          </p>

          <h2 className="text-3xl font-bold text-green-600 mt-2">
            %94
          </h2>

        </div>

        <div>

          <p className="font-semibold mb-3">
            Neden?
          </p>

          <ul className="space-y-2 text-slate-600">

            <li>✅ Ali uygun</li>
            <li>✅ Ezgi uygun</li>
            <li>✅ Ayşe uygun</li>
            <li>✅ Mehmet uygun</li>

          </ul>

        </div>

      </div>

    </div>
  );
}