import React, {useState} from "react";
import axios from "axios";
import { useNavigate } from "react-router-dom";

export default function Login(){
  const [email,setEmail]=useState("");
  const [password,setPassword]=useState("");
  const nav = useNavigate();

  async function submit(e){
    e.preventDefault();
    try{
      const params = new URLSearchParams();
      params.append("username", email);
      params.append("password", password);
      const res = await axios.post(`${import.meta.env.VITE_AUTH_URL || "http://localhost:8001"}/token`, params);
      const token = res.data.access_token;
      localStorage.setItem("pf_token", token);
      nav("/");
    }catch(err){
      alert("Login failed");
    }
  }

  return (
    <div className="min-h-screen flex items-center justify-center bg-gradient-to-r from-indigo-600 to-purple-600 text-white">
      <form onSubmit={submit} className="bg-white/10 p-8 rounded-2xl backdrop-blur-md w-[420px]">
        <h2 className="text-2xl font-bold mb-6">Welcome back</h2>
        <label className="block mb-2">Email</label>
        <input className="w-full p-2 rounded-md mb-4 bg-white/20" value={email} onChange={e=>setEmail(e.target.value)} />
        <label className="block mb-2">Password</label>
        <input type="password" className="w-full p-2 rounded-md mb-6 bg-white/20" value={password} onChange={e=>setPassword(e.target.value)} />
        <button className="w-full py-2 rounded-lg bg-white text-indigo-700 font-bold">Sign in</button>
      </form>
    </div>
  )
}
