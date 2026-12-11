import { useEffect, useState } from "react";
import { API } from "./config.js";
import AuthScreen from "./AuthScreen.jsx";
import Dashboard from "./Dashboard.jsx";
import Landing from "./Landing.jsx";

export default function App() {
  const [token, setToken] = useState(() => localStorage.getItem("token"));
  const [screen, setScreen] = useState(() =>
    localStorage.getItem("token") ? "dashboard" : "landing"
  );
  const [username, setUsername] = useState(
    () => localStorage.getItem("username") || ""
  );
  const [profile, setProfile] = useState(null);

  useEffect(() => {
    let cancelled = false;
    fetch(`${API}/auth/me`, { credentials: "include" })
      .then((response) => (response.ok ? response.json() : null))
      .then((data) => {
        if (cancelled || !data) return;
        if (data.access_token && data.access_token !== token) {
          localStorage.setItem("token", data.access_token);
          setToken(data.access_token);
        }
        setProfile(data);
        setUsername(data.name || "");
        if (!token) setScreen("dashboard");
      })
      .catch(() => {});

    return () => {
      cancelled = true;
    };
  }, [token]);

  const logout = async () => {
    try {
      await fetch(`${API}/auth/logout`, {
        method: "POST",
        credentials: "include",
      });
    } catch {
      // Clear the local session even if the API is unavailable.
    } finally {
      localStorage.removeItem("token");
      localStorage.removeItem("username");
      setToken(null);
      setUsername("");
      setProfile(null);
      setScreen("landing");
    }
  };

  const onAuthed = (newToken, name) => {
    localStorage.setItem("token", newToken);
    localStorage.setItem("username", name);
    setToken(newToken);
    setUsername(name);
    setScreen("dashboard");
  };

  const onUsernameChange = (name) => {
    localStorage.setItem("username", name);
    setUsername(name);
  };

  if (screen === "dashboard") {
    return (
      <Dashboard
        token={token}
        username={username}
        profile={profile}
        onLogout={logout}
        onUsernameChange={onUsernameChange}
      />
    );
  }

  return (
    <>
      <Landing onStart={() => setScreen(token ? "dashboard" : "auth")} />
      {screen === "auth" && (
        <AuthScreen
          onAuthed={onAuthed}
          onBack={() => setScreen("landing")}
        />
      )}
    </>
  );
}
