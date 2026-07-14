const days = [
  { day: "Pzt", meetings: 3 },
  { day: "Sal", meetings: 5 },
  { day: "Çar", meetings: 2 },
  { day: "Per", meetings: 6 },
  { day: "Cum", meetings: 4 },
];

export default function WeeklyActivity() {
  return (
    <div className="bg-white rounded-2xl border border-slate-200 shadow-sm p-6">
      <h2 className="text-xl font-bold mb-6">
        Haftalık Aktivite
      </h2>

      <div className="space-y-4">
        {days.map((item) => (
          <div key={item.day}>
            <div className="flex justify-between mb-2 text-sm">
              <span>{item.day}</span>
              <span>{item.meetings} toplantı</span>
            </div>

            <div className="w-full h-2 bg-slate-200 rounded-full">
              <div
                className="h-2 bg-blue-600 rounded-full"
                style={{ width: `${item.meetings * 15}%` }}
              />
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}