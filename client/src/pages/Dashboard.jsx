import React, {useEffect, useState} from "react";
import axios from "axios";
import { LineChart, Line, CartesianGrid, XAxis, YAxis, Tooltip, ResponsiveContainer } from "recharts";

export default function Dashboard(){
  const [data, setData] = useState([]);
  useEffect(()=>{
    // fetch transactions and prepare sample chart
    const token = localStorage.getItem("pf_token");
    if(!token) { return; }
    axios.get(`${import.meta.env.VITE_TX_URL||"http://localhost:8002"}/transactions/`, { headers: { Authorization: `Bearer ${token}` }})
      .then(res=>{
        const tx = res.data;
        // aggregate by date for example chart
        const map = {};
        tx.forEach(t=>{
          const d = new Date(t.date).toISOString().slice(0,10);
          map[d] = (map[d] || 0) + Math.abs(t.amount);
        });
        const arr = Object.keys(map).slice(0,14).map(k=>({date:k, amount: map[k]}));
        setData(arr);
      }).catch(e=> console.log(e));
  },[]);

  return (
    <div className="min-h-screen p-8 bg-slate-50">
      <div className="max-w-5xl mx-auto">
        <h1 className="text-3xl font-bold mb-4">Dashboard</h1>
        <div className="bg-white rounded-2xl shadow p-6">
          <h2 className="font-semibold mb-2">Spending (last days)</h2>
          <div style={{width: "100%", height: 300}}>
            <ResponsiveContainer>
              <LineChart data={data}>
                <CartesianGrid strokeDasharray="3 3"/>
                <XAxis dataKey="date"/>
                <YAxis />
                <Tooltip />
                <Line type="monotone" dataKey="amount" stroke="#8884d8" strokeWidth={3} />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>
    </div>
  );
}
