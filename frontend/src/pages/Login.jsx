import { useState } from "react";
import { useNavigate } from "react-router-dom";

import api from "../services/api";

function Login() {

  const navigate = useNavigate();

  const [email, setEmail] =
    useState("");

  const [password, setPassword] =
    useState("");

  const [message, setMessage] =
    useState("");

  const handleLogin = async (e) => {

    e.preventDefault();

    try {

      const response =
        await api.post(
          "/auth/login",
          {
            email,
            password
          }
        );

      localStorage.setItem(
        "token",
        response.data.token
      );

      localStorage.setItem(
        "role",
        response.data.role
      );

      navigate("/dashboard");

    } catch (error) {

      setMessage(
        error.response?.data?.message ||
        "Login Failed"
      );
    }
  };

  return (

    <div
      style={{
        width: "400px",
        margin: "100px auto",
        border: "1px solid #ccc",
        padding: "20px",
        borderRadius: "10px"
      }}
    >

      <h2>
        Medical Image Analysis
      </h2>

      <form onSubmit={handleLogin}>

        <input
          type="email"
          placeholder="Email"
          value={email}
          onChange={(e)=>
            setEmail(e.target.value)
          }
          style={{
            width:"100%",
            padding:"10px",
            marginBottom:"10px"
          }}
        />

        <input
          type="password"
          placeholder="Password"
          value={password}
          onChange={(e)=>
            setPassword(e.target.value)
          }
          style={{
            width:"100%",
            padding:"10px",
            marginBottom:"10px"
          }}
        />

        <button
          type="submit"
          style={{
            width:"100%",
            padding:"10px"
          }}
        >
          Login
        </button>

      </form>

      <p>
        {message}
      </p>

    </div>
  );
}

export default Login;