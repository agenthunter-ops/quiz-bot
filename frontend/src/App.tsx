import { Link, Route, Routes } from "react-router-dom";
import { EditCard } from "./pages/EditCard";
import { ReviewQueue } from "./pages/ReviewQueue";

function HomePage() {
  return (
    <div>
      <h1>Knowledge Retention Quiz Bot</h1>
      <p>Core review UI will be available at /review.</p>
    </div>
  );
}

export function App() {
  return (
    <main className="container">
      <nav>
        <Link to="/">Home</Link> | <Link to="/review">Review</Link>
      </nav>
      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route path="/review" element={<ReviewQueue />} />
        <Route path="/cards/:cardId/edit" element={<EditCard />} />
      </Routes>
    </main>
  );
}
