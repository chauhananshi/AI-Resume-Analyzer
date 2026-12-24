// import { useState } from "react";
// function App() {
//   const [file, setFile] = useState(null);
//   const [jobDescription, setJobDescription] = useState("");


//   const handleAnalyze = async () => {
//   const formData = new FormData();

//   formData.append("file", file);
//   formData.append("job_description", jobDescription);

//   const response = await fetch("http://127.0.0.1:8000/analyze-resume", {
//     method: "POST",
//     body: formData
//   });

//   const data = await response.json();

//   console.log(data);
// };



//   return (
//     <div>
//       <h1>AI Resume Analyzer</h1>
//       <p>Analyze your resume with AI</p>
//       <input
//   type="file"
//   accept=".pdf"
//   onChange={(e) => setFile(e.target.files[0])}
// />

// {file && <p>Selected File: {file.name}</p>}

// <textarea
//   placeholder="Paste Job Description here..."
//   rows="8"
//   value={jobDescription}
//   onChange={(e) => setJobDescription(e.target.value)}
// />


// <button onClick={handleAnalyze}>
//   Analyze Resume
// </button>


//     </div>
//   )
// }

// export default App







// import { useState } from "react";

// function App() {
//   const [file, setFile] = useState(null);
//   const [jobDescription, setJobDescription] = useState("");
//   const [result, setResult] = useState(null);

//   const handleAnalyze = async () => {
//     const formData = new FormData();

//     formData.append("file", file);
//     formData.append("job_description", jobDescription);

//     const response = await fetch(
//       "http://127.0.0.1:8000/analyze-resume",
//       {
//         method: "POST",
//         body: formData
//       }
//     );

//     const data = await response.json();

//     setResult(data);
//   };

//   return (
//     <div>
//       <h1>AI Resume Analyzer</h1>
//       <p>Analyze your resume with AI</p>

//       <input
//         type="file"
//         accept=".pdf"
//         onChange={(e) => setFile(e.target.files[0])}
//       />

//       {file && <p>Selected File: {file.name}</p>}

//       <textarea
//         placeholder="Paste Job Description here..."
//         rows="8"
//         value={jobDescription}
//         onChange={(e) => setJobDescription(e.target.value)}
//       />

//       <br />

//       <button onClick={handleAnalyze}>
//         Analyze Resume
//       </button>

//       {result && (
//         <div>
//           <h2>Analysis Result</h2>

//           <h3>
//             Matching Score: {result.skill_analysis.matching_score}%
//           </h3>

//           <h3>Matched Skills</h3>
//           <p>{result.skill_analysis.matched_skills.join(", ")}</p>

//           <h3>Missing Skills</h3>
//           <p>{result.skill_analysis.missing_skills.join(", ")}</p>

//           <h3>Suggestions</h3>

//           {result.suggestions.map((suggestion, index) => (
//             <p key={index}>{suggestion}</p>
//           ))}
//         </div>
//       )}
//     </div>
//   );
// }

// export default App;








import { useState } from "react";
import "./App.css";

function App() {
  const [file, setFile] = useState(null);
  const [jobDescription, setJobDescription] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleAnalyze = async () => {

    // Form Validation
    if (!file) {
      setError("Please upload your resume first.");
      return;
    }

    if (!jobDescription.trim()) {
      setError("Please enter a Job Description.");
      return;
    }

    setError("");
    setResult(null);
    setLoading(true);

    try {
      const formData = new FormData();

      formData.append("file", file);
      formData.append("job_description", jobDescription);

      const response = await fetch(
        "https://ai-resume-analyzer-85u5.onrender.com/analyze-resume",
        {
          method: "POST",
          body: formData
        }
      );

      if (!response.ok) {
  const errorData = await response.json();
  throw new Error(errorData.detail);
}

      const data = await response.json();
      setResult(data);

    } catch (err) {
      setError(err.message);

    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">

      <div className="header">
        <h1>AI Resume Analyzer</h1>
        <p>Analyze your resume with AI</p>
      </div>

      <div className="upload-section">

        <h2>Upload Your Resume</h2>

        <input
          type="file"
          accept=".pdf"
          onChange={(e) => {
            setFile(e.target.files[0]);
            setError("");
          }}
        />

        {file && <p>Selected File: {file.name}</p>}

        <textarea
          placeholder="Paste Job Description here..."
          rows="8"
          value={jobDescription}
          onChange={(e) => {
            setJobDescription(e.target.value);
            setError("");
          }}
        />

        {error && <p className="error">{error}</p>}

        <button onClick={handleAnalyze} disabled={loading}>
          {loading ? "Analyzing..." : "Analyze Resume"}
        </button>

      </div>

      {result && (
        <div className="result-section">

          <h2>Analysis Result</h2>

          <div className="skill-box">
            <h3>Matching Score</h3>

            <p className="score">
              {result.skill_analysis.matching_score}%
            </p>

            <div className="progress-bar">
              <div
                className="progress-fill"
                style={{
                  width: `${result.skill_analysis.matching_score}%`
                }}
              ></div>
            </div>
          </div>

          <div className="skill-box">
            <h3>Matched Skills</h3>

            <div className="skills-container">
              {result.skill_analysis.matched_skills.map((skill, index) => (
                <span className="matched-tag" key={index}>
                  {skill}
                </span>
              ))}
            </div>
          </div>

          <div className="skill-box">
            <h3>Missing Skills</h3>

            <div className="skills-container">
              {result.skill_analysis.missing_skills.map((skill, index) => (
                <span className="missing-tag" key={index}>
                  {skill}
                </span>
              ))}
            </div>
          </div>

          <div className="skill-box">
            <h3>Suggestions</h3>

            {result.suggestions.map((suggestion, index) => (
              <p className="suggestion" key={index}>
                {suggestion}
              </p>
            ))}
          </div>

        </div>
      )}

    </div>
  );
}

export default App;
