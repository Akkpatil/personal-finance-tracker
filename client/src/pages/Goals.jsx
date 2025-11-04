import React from "react";

export default function Goals(){
  // sample static UI
  const goals = [
    {id:1, name:"Emergency Fund", target:10000, saved:4200},
    {id:2, name:"Vacation", target:2000, saved:1200},
  ];
  return (
    <div className="min-h-screen p-8 bg-slate-50">
      <div className="max-w-4xl mx-auto">
        <h1 className="text-2xl font-bold mb-4">Goals</h1>
        <div className="space-y-4">
          {goals.map(g=> {
            const pct = Math.min(100, Math.round((g.saved/g.target)*100));
            return (
              <div key={g.id} className="bg-white p-4 rounded shadow">
                <div className="flex justify-between"><div>{g.name}</div><div>{g.saved}/{g.target}</div></div>
                <div className="w-full bg-gray-200 rounded-full h-3 mt-2">
                  <div style={{width: `${pct}%`}} className="bg-green-500 h-3 rounded-full"></div>
                </div>
              </div>
            )
          })}
        </div>
      </div>
    </div>
  );
}
