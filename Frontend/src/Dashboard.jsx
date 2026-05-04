import { useState, useEffect } from "react";
import {
  BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer,
  PieChart, Pie, Cell,
} from "recharts";
import "./Dashboard.css";

const BASE_URL = "http://127.0.0.1:8000";

async function apiFetch(path) {
  const res = await fetch(`${BASE_URL}${path}`);
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  return res.json();
}

//Mock data (matches FastAPI response shape)
const MOCK_CITY = [
  { city: "Mumbai", count: 132 },
  { city: "Delhi", count: 118 },
  { city: "Bangalore", count: 97 },
  { city: "Hyderabad", count: 74 },
  { city: "Chennai", count: 63 },
  { city: "Pune", count: 51 },
  { city: "Kolkata", count: 44 },
  { city: "Ahmedabad", count: 38 },
];

const MOCK_CATEGORY = [
  { category: "Restaurants", count: 145 },
  { category: "Healthcare", count: 98 },
  { category: "Education", count: 87 },
  { category: "Retail", count: 76 },
  { category: "Finance", count: 54 },
  { category: "Real Estate", count: 47 },
  { category: "Automotive", count: 39 },
  { category: "Other", count: 71 },
];

const MOCK_SOURCE = [
  { source: "Justdial", count: 210 },
  { source: "Sulekha", count: 165 },
  { source: "IndiaMart", count: 142 },
  { source: "Google Maps", count: 100 },
];

const PIE_COLORS = ["#3b82f6", "#06b6d4", "#8b5cf6", "#f59e0b", "#10b981", "#ef4444", "#f97316", "#ec4899"];

// Sub-components 
const CustomTooltip = ({ active, payload, label }) => {
  if (active && payload?.length) {
    return (
      <div className="tooltip">
        <p className="tooltip-label">{label}</p>
        <p className="tooltip-value">{payload[0].value} listings</p>
      </div>
    );
  }
  return null;
};

const StatCard = ({ icon, label, value, accent }) => (
  <div className="stat-card">
    <div className="stat-icon" style={{ background: accent + "22", color: accent }}>
      {icon}
    </div>
    <div>
      <p className="stat-label">{label}</p>
      <p className="stat-value">{typeof value === "number" ? value.toLocaleString() : value}</p>
    </div>
  </div>
);

const ChartCard = ({ title, subtitle, children }) => (
  <div className="chart-card">
    <p className="chart-title">{title}</p>
    <p className="chart-subtitle">{subtitle}</p>
    {children}
  </div>
);

// Main Dashboard
export default function Dashboard() {
  const [cityData, setCityData] = useState(MOCK_CITY);
  const [categoryData, setCategoryData] = useState(MOCK_CATEGORY);
  const [sourceData, setSourceData] = useState(MOCK_SOURCE);
  const [loading, setLoading] = useState(false);
  const [usingMock, setUsingMock] = useState(true);
  const [error, setError] = useState(null);

  const totalListings = sourceData.reduce((s, d) => s + d.count, 0);
  const topSource = [...sourceData].sort((a, b) => b.count - a.count)[0]?.source ?? "—";

  // FAST API integration

  const loadData = async () => {
    setLoading(true);
    setError(null);
    try {
      const [city, category, source] = await Promise.all([
        apiFetch("/dashboard/city-count"),
        apiFetch("/dashboard/category-count"),
        apiFetch("/dashboard/source-count"),
      ]);
      setCityData(city);
      setCategoryData(category);
      setSourceData(source);
      setUsingMock(false);
    } catch (err) {
      setError("Could not reach API — showing mock data.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => { loadData(); }, []);


  return (
    <div className="dashboard">

      {/* Header */}
      <header className="db-header">
        <div>
          <h1 className="db-title">Business Listings Dashboard</h1>
          <span className={`badge ${usingMock ? "mock" : "live"}`}>
            {usingMock ? "Mock Data — connect FastAPI to go live" : "Live Data"}
          </span>
        </div>
        <button className="refresh-btn" disabled={loading}
          onClick={loadData}>
          {loading ? "Loading…" : "↻ Refresh"}
        </button>
      </header>

      {error && <div className="error-bar">{error}</div>}

      {/* Stat Cards */}
      <section className="stat-grid">
        <StatCard icon="📋" label="Total Listings" value={totalListings} accent="#3b82f6" />
        <StatCard icon="🏙️" label="Cities Covered" value={cityData.length} accent="#06b6d4" />
        <StatCard icon="🏷️" label="Categories" value={categoryData.length} accent="#8b5cf6" />
        <StatCard icon="🌐" label="Top Source" value={topSource} accent="#f59e0b" />
      </section>

      {/* Row 1: City + Source bar charts */}
      <div className="charts-row">
        <ChartCard title="City-wise Listings" subtitle="Total listings per city">
          <ResponsiveContainer width="100%" height={270}>
            <BarChart data={cityData} margin={{ top: 8, right: 8, left: -10, bottom: 48 }}>
              <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.05)" />
              <XAxis dataKey="city" tick={{ fill: "#64748b", fontSize: 11 }}
                angle={-35} textAnchor="end" interval={0} />
              <YAxis tick={{ fill: "#64748b", fontSize: 11 }} />
              <Tooltip content={<CustomTooltip />} cursor={{ fill: "rgba(59,130,246,0.08)" }} />
              <Bar dataKey="count" fill="#3b82f6" radius={[4, 4, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </ChartCard>

        <ChartCard title="Source-wise Listings" subtitle="Listings per data source">
          <ResponsiveContainer width="100%" height={270}>
            <BarChart data={sourceData} margin={{ top: 8, right: 8, left: -10, bottom: 16 }}>
              <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.05)" />
              <XAxis dataKey="source" tick={{ fill: "#64748b", fontSize: 11 }} />
              <YAxis tick={{ fill: "#64748b", fontSize: 11 }} />
              <Tooltip content={<CustomTooltip />} cursor={{ fill: "rgba(6,182,212,0.08)" }} />
              <Bar dataKey="count" fill="#06b6d4" radius={[4, 4, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </ChartCard>
      </div>

      {/* Row 2: Category pie + table */}
      <div className="charts-row">
        <ChartCard title="Category-wise Listings" subtitle="Business type distribution">
          <ResponsiveContainer width="100%" height={300}>
            <PieChart>
              <Pie stroke="none" data={categoryData} dataKey="count" nameKey="category"
                cx="50%" cy="50%" innerRadius={65} outerRadius={110}
                paddingAngle={3}
                label={({ category, percent }) => `${category} (${(percent * 100).toFixed(0)}%)`}>
                {categoryData.map((_, i) => (
                  <Cell key={i} fill={PIE_COLORS[i % PIE_COLORS.length]} />
                ))}
              </Pie>
              <Tooltip formatter={(v) => [`${v} listings`, "Count"]} />
            </PieChart>
          </ResponsiveContainer>
        </ChartCard>

        <ChartCard title="Category Breakdown" subtitle="Ranked by listing count">
          <div className="table-wrap">
            <table className="listing-table">
              <thead>
                <tr><th>#</th><th>Category</th><th>Count</th><th>Share</th></tr>
              </thead>
              <tbody>
                {[...categoryData].sort((a, b) => b.count - a.count).map((row, i) => {
                  const share = ((row.count / totalListings) * 100).toFixed(1);
                  return (
                    <tr key={row.category}>
                      <td className="rank">{i + 1}</td>
                      <td>
                        <span className="dot" style={{ background: PIE_COLORS[i % PIE_COLORS.length] }} />
                        {row.category}
                      </td>
                      <td className="bold">{row.count}</td>
                      <td>
                        <div className="bar-cell">
                          <div className="bar-fill"
                            style={{
                              width: `${Math.min(parseFloat(share), 100)}%`,
                              background: PIE_COLORS[i % PIE_COLORS.length]
                            }} />
                          <span>{share}%</span>
                        </div>
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        </ChartCard>
      </div>

      <footer className="db-footer">
        Business Listings Dashboard · Honeybee Digital Internship Assignment
      </footer>
    </div>
  );
}