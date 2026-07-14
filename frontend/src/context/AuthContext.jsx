import { createContext, useContext, useState, useEffect } from "react";

const AuthContext = createContext();

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);


  // Uygulama açıldığında giriş yapan kullanıcıyı kontrol et
  useEffect(() => {
    const savedUser = localStorage.getItem("currentUser");

    if (savedUser) {
      setUser(JSON.parse(savedUser));
    }

    setLoading(false);
  }, []);


  // REGISTER
  const register = async (userData) => {
    try {
      const existingUsers =
        JSON.parse(localStorage.getItem("users")) || [];


      // Aynı email var mı kontrol et
      const userExists = existingUsers.some(
        (u) => u.email === userData.email
      );


      if (userExists) {
        return {
          success: false,
          message: "Bu e-posta adresi zaten kayıtlı!"
        };
      }


      // Yeni kullanıcı
      const newUser = {
        id: userData.id,
        name: userData.name,
        role: userData.role,
        email: userData.email,
        password: userData.password
      };


      // Listeye ekle
      existingUsers.push(newUser);


      // Kaydet
      localStorage.setItem(
        "users",
        JSON.stringify(existingUsers)
      );


      return {
        success: true
      };


    } catch (error) {

      return {
        success: false,
        message: error.message
      };

    }
  };



  // LOGIN
  const login = async (email, password) => {
    try {

      const existingUsers =
        JSON.parse(localStorage.getItem("users")) || [];


      const foundUser = existingUsers.find(
        (u) =>
          u.email === email &&
          u.password === password
      );


      if (!foundUser) {

        return {
          success: false,
          message: "E-posta veya şifre hatalı!"
        };

      }


      // Kullanıcıyı state'e al
      setUser(foundUser);


      // Oturumu kaydet
      localStorage.setItem(
        "currentUser",
        JSON.stringify(foundUser)
      );


      return {
        success: true
      };


    } catch(error) {

      return {
        success:false,
        message:error.message
      };

    }
  };



  // LOGOUT
  const logout = () => {

    setUser(null);

    localStorage.removeItem("currentUser");

  };



  return (
    <AuthContext.Provider
      value={{
        user,
        register,
        login,
        logout,
        loading
      }}
    >
      {!loading && children}
    </AuthContext.Provider>
  );

}



export function useAuth() {

  return useContext(AuthContext);

}