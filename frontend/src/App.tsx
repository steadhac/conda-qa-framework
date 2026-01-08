import React from "react";
import IrisForm from "./components/IrisForm.tsx";

const App: React.FC = () => {
  return (
    <div>
      <h1 style={{ 
        textAlign: "center", 
        marginTop: "2rem",
        color: "#333",
        fontFamily: "sans-serif"
      }}>
        Conda QA Framework Demo
      </h1>
      <IrisForm />
    </div>
  );
};

export default App;
