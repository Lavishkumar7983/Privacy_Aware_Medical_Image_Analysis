import { Link } from "react-router-dom";

function Navbar() {

  const logout = () => {

    localStorage.removeItem(
      "token"
    );

    localStorage.removeItem(
      "role"
    );

    window.location.href = "/";
  };

  return (
    <div
      style={{
        display: "flex",
        gap: "20px",
        padding: "15px",
        background: "#ececec"
      }}
    >
      <Link to="/dashboard">
        Dashboard
      </Link>

      <Link to="/upload">
        Upload
      </Link>

      <button onClick={logout}>
        Logout
      </button>
    </div>
  );
}

export default Navbar;