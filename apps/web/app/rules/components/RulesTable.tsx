"use client";

import { useEffect, useState } from "react";
import { api } from "../../../lib/api";

type Rule = {
  id: number;
  chain: string;
  action: string;
};

export default function RulesTable() {
  const [rules, setRules] = useState<Rule[]>([]);

  useEffect(() => {
    api<Rule[]>("/v1/rules").then(setRules).catch(console.error);
  }, []);

  return (
    <table className="min-w-full border mt-4">
      <thead>
        <tr>
          <th className="border px-4 py-2 text-left">ID</th>
          <th className="border px-4 py-2 text-left">Chain</th>
          <th className="border px-4 py-2 text-left">Action</th>
        </tr>
      </thead>
      <tbody>
        {rules.map((rule) => (
          <tr key={rule.id}>
            <td className="border px-4 py-2">{rule.id}</td>
            <td className="border px-4 py-2">{rule.chain}</td>
            <td className="border px-4 py-2">{rule.action}</td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}
