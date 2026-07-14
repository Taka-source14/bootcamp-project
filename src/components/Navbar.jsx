import { useState } from "react";
import { Bell, Search, LogOut } from "lucide-react";
import { useLocation, useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";


export default function Navbar() {

  const location = useLocation();
  const navigate = useNavigate();

  const { logout, user } = useAuth();


  const [showNotifications, setShowNotifications] = useState(false);


  const notifications = [
    {
      id: 1,
      text: "AI toplantı önerisi hazır",
      time: "5 dk önce"
    },
    {
      id: 2,
      text: "Yarın 14:00'da toplantınız var",
      time: "1 saat önce"
    },
    {
      id: 3,
      text: "Yeni katılımcı eklendi",
      time: "Dün"
    }
  ];



  const profile = user || {
    name: "Kullanıcı",
    role: "",
    avatar: ""
  };



  const handleLogout = () => {

    logout();

    navigate("/login");

  };



  const getInitial = (fullName) => {

    return fullName
      ? fullName.charAt(0).toUpperCase()
      : "U";

  };



  const pageInfo = {

    "/": {
      title: "Dashboard",
      subtitle:
      `Günaydın ${profile.name.split(" ")[0]} 👋 Bugün 3 toplantın var.`,
    },


    "/calendar": {
      title: "Takvim",
      subtitle:
      "Toplantılarınızı yönetin ve yeni etkinlikler oluşturun.",
    },


    "/analytics": {
      title: "Analitik",
      subtitle:
      "Toplantı performansınızı analiz edin.",
    },


    "/planner": {
      title: "AI Planner",
      subtitle:
      "Yapay zekâ ile en uygun toplantı zamanını planlayın.",
    },


    "/settings": {
      title: "Profil Ayarları",
      subtitle:
      "Kişisel bilgilerinizi ve profilinizi yönetin.",
    },

  };



  const current = pageInfo[location.pathname] || {

    title: "SmartSched",
    subtitle: "AI Meeting Assistant",

  };




  return (

    <header
      className="
      sticky top-4 z-50 mx-6 mt-6
      rounded-3xl
      border border-white/40
      bg-white/60
      backdrop-blur-xl
      shadow-lg
      px-8
      py-5
      flex
      items-center
      justify-between
      "
    >



      {/* Sol Alan */}

      <div>

        <h1 className="text-3xl font-bold text-slate-800">

          {current.title}

        </h1>


        <p className="text-sm text-slate-500 mt-1">

          {current.subtitle}

        </p>


      </div>





      {/* Sağ Alan */}

      <div className="flex items-center gap-5">



        
        {/* Bildirim */}

        <div className="relative">


          <button

            onClick={() =>
              setShowNotifications(!showNotifications)
            }


            className="
            relative
            rounded-2xl
            bg-white/70
            backdrop-blur-md
            border border-white/40
            p-3
            hover:scale-105
            transition-all
            "

          >

            <Bell size={22}/>


            {
              notifications.length > 0 && (

                <span
                  className="
                  absolute
                  right-3
                  top-3
                  h-2
                  w-2
                  rounded-full
                  bg-red-500
                  "
                />

              )
            }


          </button>




          {/* Bildirim Paneli */}

          {
            showNotifications && (

              <div
                className="
                absolute
                right-0
                top-14
                w-80
                bg-white
                rounded-2xl
                shadow-xl
                border
                border-slate-200
                p-4
                "
              >

                <h3 className="font-bold text-slate-800 mb-3">

                  Bildirimler

                </h3>



                <div className="space-y-2">


                  {
                    notifications.map((item)=>(


                      <div

                        key={item.id}

                        className="
                        p-3
                        rounded-xl
                        hover:bg-slate-50
                        transition
                        "

                      >

                        <p className="text-sm font-medium">

                          {item.text}

                        </p>


                        <p className="text-xs text-slate-400 mt-1">

                          {item.time}

                        </p>


                      </div>


                    ))
                  }


                </div>


              </div>

            )
          }


        </div>







        {/* Çıkış */}

        <button

          onClick={handleLogout}

          className="
          p-3
          rounded-2xl
          bg-white/70
          backdrop-blur-md
          border border-white/40
          text-slate-500
          hover:text-red-600
          hover:bg-red-50
          hover:scale-105
          transition-all
          "

          title="Çıkış Yap"

        >

          <LogOut size={20}/>

        </button>






        {/* Profil */}

        <div

          onClick={() => navigate("/settings")}

          className={`
          flex items-center gap-3
          rounded-2xl
          bg-white/70
          backdrop-blur-md
          border
          px-4
          py-2
          cursor-pointer
          hover:scale-105
          transition-all

          ${
            location.pathname === "/settings"
            ? "border-blue-500/50 bg-blue-50/40"
            : "border-white/40"
          }

          `}

        >



          {
            profile.avatar ?

            (

              <img

                src={profile.avatar}

                alt="Profil"

                className="
                h-11
                w-11
                rounded-full
                object-cover
                border-2
                border-white
                shadow-sm
                "

              />

            )

            :

            (

              <div

                className="
                flex
                h-11
                w-11
                items-center
                justify-center
                rounded-full
                bg-gradient-to-r
                from-blue-500
                to-violet-500
                text-white
                font-bold
                text-lg
                "

              >

                {getInitial(profile.name)}

              </div>

            )

          }




          <div>

            <p className="font-semibold text-slate-800">

              {profile.name}

            </p>


            <p className="text-xs text-slate-500">

              {profile.role}

            </p>


          </div>


        </div>



      </div>



    </header>

  );

}