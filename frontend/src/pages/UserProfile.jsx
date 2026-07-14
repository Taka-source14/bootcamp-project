import { useState } from "react";
import { 
  User, 
  Mail, 
  Briefcase, 
  Save, 
  CheckCircle, 
  Sparkles
} from "lucide-react";
import { useAuth } from "../context/AuthContext";


export default function UserProfile() {

  const { user } = useAuth();


  const [profile, setProfile] = useState({
    name: user?.name || "",
    role: user?.role || "",
    email: user?.email || "",
  });


  const [isSaved, setIsSaved] = useState(false);



  const handleSave = (e) => {

    e.preventDefault();


    const updatedProfile = {
      ...user,
      name: profile.name,
      role: profile.role,
      email: profile.email
    };


    // currentUser güncelle
    localStorage.setItem(
      "currentUser",
      JSON.stringify(updatedProfile)
    );


    // users listesini güncelle
    const users =
      JSON.parse(localStorage.getItem("users")) || [];


    const updatedUsers = users.map((u)=>{

      if(u.id === user.id){

        return updatedProfile;

      }

      return u;

    });


    localStorage.setItem(
      "users",
      JSON.stringify(updatedUsers)
    );



    setIsSaved(true);


    setTimeout(()=>{

      setIsSaved(false);

    },3000);

  };



  return (

    <div className="flex justify-center p-6">


      <div
        className="
        w-full 
        max-w-2xl 
        bg-white/60 
        backdrop-blur-xl 
        rounded-3xl 
        border 
        border-white/50 
        shadow-xl 
        p-8
        "
      >



        <div className="flex justify-between items-start mb-8">


          <div>

            <h1
              className="
              text-3xl 
              font-bold 
              text-slate-800 
              flex 
              items-center 
              gap-2
              "
            >

              <User 
                className="text-blue-600" 
                size={32}
              />

              Profil Ayarları

            </h1>


            <p className="text-slate-500 mt-1">

              Kişisel bilgilerinizi güncelleyebilirsiniz.

            </p>


          </div>


          <Sparkles 
            className="text-violet-500 animate-pulse" 
            size={24}
          />


        </div>





        <form 
          onSubmit={handleSave}
          className="space-y-6"
        >



          {/* İsim */}

          <div>

            <label className="font-medium text-slate-700 flex gap-2 mb-2">

              <User 
                size={16}
                className="text-slate-400"
              />

              Ad Soyad

            </label>


            <input

              value={profile.name}

              onChange={(e)=>
                setProfile({
                  ...profile,
                  name:e.target.value
                })
              }


              className="
              w-full 
              rounded-xl 
              border 
              border-slate-200 
              p-3 
              bg-white/70
              "

            />

          </div>






          {/* Rol */}

          <div>

            <label className="font-medium text-slate-700 flex gap-2 mb-2">

              <Briefcase
                size={16}
                className="text-slate-400"
              />

              Rol / Departman

            </label>



            <input

              value={profile.role}

              onChange={(e)=>
                setProfile({
                  ...profile,
                  role:e.target.value
                })
              }


              className="
              w-full 
              rounded-xl 
              border 
              border-slate-200 
              p-3 
              bg-white/70
              "

            />


          </div>






          {/* Email */}

          <div>


            <label className="font-medium text-slate-700 flex gap-2 mb-2">

              <Mail
                size={16}
                className="text-slate-400"
              />

              E-posta

            </label>



            <input

              type="email"

              value={profile.email}

              onChange={(e)=>
                setProfile({
                  ...profile,
                  email:e.target.value
                })
              }


              className="
              w-full 
              rounded-xl 
              border 
              border-slate-200 
              p-3 
              bg-white/70
              "

            />

          </div>







          <div className="flex justify-between items-center pt-4 border-t">


            {
              isSaved && (

                <div className="flex items-center gap-2 text-green-600">

                  <CheckCircle size={18}/>

                  Kaydedildi

                </div>

              )

            }




            <button

              type="submit"

              className="
              ml-auto
              flex 
              items-center 
              gap-2
              px-6 
              py-3
              rounded-xl
              bg-gradient-to-r
              from-blue-600
              to-violet-600
              text-white
              font-semibold
              "

            >

              <Save size={18}/>

              Kaydet


            </button>


          </div>



        </form>


      </div>


    </div>

  );

}