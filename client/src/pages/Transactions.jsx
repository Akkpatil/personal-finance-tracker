import React, {useEffect, useState} from "react";
import axios from "axios";

export default function Transactions(){
  const [txs, setTxs] = useState([]);
  useEffect(()=> fetchTxs(), []);

  function fetchTxs(){
    const token = localStorage.getItem("pf_token");
    axios.get(`${import.meta.env.VITE_TX_URL||"http://localhost:8002"}/transactions/`, { headers: { Authorization: `Bearer ${token}` }})
      .then(res=> setTxs(res.data))
      .catch(()=> setTxs([]));
  }

  async function uploadCSV(e){
    const file = e.target.files[0];
    const fd = new FormData();
    fd.append("file", file);
    const token = localStorage.getItem("pf_token");
    await axios.post(`${import.meta.env.VITE_TX_URL||"http://localhost:8002"}/transactions/upload_csv`, fd, { headers: { Authorization: `Bearer ${token}`, "Content-Type": "multipart/form-data" }});
    fetchTxs();
  }

  return (
    <div className="min-h-screen p-8 bg-slate-50">
      <div className="max-w-5xl mx-auto">
        <div className="flex justify-between mb-4">
          <h1 className="text-2xl font-bold">Transactions</h1>
          <input type="file" accept=".csv" onChange={uploadCSV} />
        </div>
        <div className="bg-white rounded-2xl shadow p-4">
          <table className="w-full">
            <thead><tr><th>Date</th><th>Description</th><th>Category</th><th>Amount</th></tr></thead>
            <tbody>
              {txs.map(t=>(
                <tr key={t.id} className="border-t">
                  <td>{new Date(t.date).toLocaleDateString()}</td>
                  <td>{t.description}</td>
                  <td>{t.category}</td>
                  <td>{t.amount}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  )
}
