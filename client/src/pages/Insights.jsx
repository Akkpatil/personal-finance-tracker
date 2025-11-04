import React, {useState} from "react";
import axios from "axios";

export default function Insights(){
  const [insight, setInsight] = useState("");
  async function fetchInsight(){
    const token = localStorage.getItem("pf_token");
    const payload = { user_id: 1, timeframe_days: 30 };
    const res = await axios.post(`${import.meta.env.VITE_AI_URL||"http://localhost:8003"}/insights`, payload);
    setInsight(res.data.summary);
  }
  return (
    <div className="min-h-screen p-8 bg-slate-50">
      <div className="max-w-4xl mx-auto">
        <h1 className="text-2xl font-bold mb-4">AI Insights</h1>
        <button className="px-4 py-2 bg-indigo-600 text-white rounded" onClick={fetchInsight}>Generate Summary</button>
        <div className="bg-white mt-4 p-4 rounded">{insight || "Press above to generate a quick insight (mocked if no Gemini key)."}</div>
      </div>
    </div>
  );
}
