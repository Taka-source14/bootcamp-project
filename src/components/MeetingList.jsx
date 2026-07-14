import MeetingItem from "./MeetingItem";

const meetings = [
  {
    title: "AI Sprint Planning",
    date: "Bugün",
    time: "14:00",
    attendees: 4,
  },
  {
    title: "Backend Review",
    date: "Yarın",
    time: "10:00",
    attendees: 5,
  },
  {
    title: "Demo Sunumu",
    date: "Cuma",
    time: "16:00",
    attendees: 6,
  },
];

export default function MeetingList() {
  return (
    <div className="bg-white rounded-2xl border border-slate-200 shadow-sm p-6">

      <h2 className="text-xl font-bold text-slate-800 mb-6">
        Yaklaşan Toplantılar
      </h2>

      <div className="space-y-4">

        {meetings.map((meeting) => (
          <MeetingItem
            key={meeting.title}
            {...meeting}
          />
        ))}

      </div>

    </div>
  );
}