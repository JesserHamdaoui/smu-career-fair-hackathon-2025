import { BrowserRouter, Routes, Route } from "react-router-dom";

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<div>smu-career-fair-hackathon-2025</div>} />
      </Routes>
    </BrowserRouter>
  );
}
