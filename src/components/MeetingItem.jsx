import { Clock3, Users } from "lucide-react";

export default function MeetingItem({
  title,
  date,
  time,
  attendees,
}) {
  return (
    <div className="flex items-center justify-between p-4 rounded-xl hover:bg-slate-50 transition cursor-pointer">

      <div>

        <h3 className="font-semibold text-slate-800">
          {title}
        </h3>

        <div className="flex items-center gap-4 mt-2 text-sm text-slate-500">

          <div className="flex items-center gap-1">
            <Clock3 size={15} />
            {date} • {time}
          </div>

          <div className="flex items-center gap-1">
            <Users size={15} />
            {attendees} kişi
          </div>

        </div>

      </div>

      <span className="px-3 py-1 rounded-full bg-green-100 text-green-700 text-sm">
        Planlandı
      </span>

    </div>
  );
}