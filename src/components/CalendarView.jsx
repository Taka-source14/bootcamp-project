import FullCalendar from "@fullcalendar/react";
import dayGridPlugin from "@fullcalendar/daygrid";
import timeGridPlugin from "@fullcalendar/timegrid";
import interactionPlugin from "@fullcalendar/interaction";

export default function CalendarView({ meetings }) {
  return (
    <FullCalendar
      plugins={[
        dayGridPlugin,
        timeGridPlugin,
        interactionPlugin,
      ]}
      initialView="dayGridMonth"
      height="650px"
      expandRows
      fixedWeekCount={false}
      editable
      selectable
      weekends
      navLinks
      nowIndicator
      headerToolbar={{
        left: "prev,next today",
        center: "title",
        right: "dayGridMonth,timeGridWeek,timeGridDay",
      }}
      buttonText={{
        today: "Bugün",
        month: "Ay",
        week: "Hafta",
        day: "Gün",
      }}
      events={meetings}
      eventDisplay="block"
      displayEventTime
      displayEventEnd={false}
      eventTimeFormat={{
        hour: "2-digit",
        minute: "2-digit",
        hour12: false,
      }}
      dayMaxEvents={2}
      dayMaxEventRows={2}
      progressiveEventRendering
    />
  );
}