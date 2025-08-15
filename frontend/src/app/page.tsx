"use client";

import { useState } from "react";
import axios from "axios";
import ReactMarkdown from "react-markdown";

export default function UploadPage() {
  const [videoURL, setVideoURL] = useState("");
  const [loading, setLoading] = useState(false);
  const [response, setResponse] = useState<null | any>(null);
  const [error, setError] = useState("");

  const handleProcess = async () => {
    setLoading(true);
    setResponse(null);
    setError("");

    try {
      const res = await axios.post(
        "http://127.0.0.1:8000/process_video/",
        { video_url: videoURL },
        {
          headers: {
            "Content-Type": "application/json",
          },
        }
      );

      const data = res.data;
      setResponse(data);
    } catch (err: any) {
      console.error(err);
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gray-50 px-6 py-10">
      <div className="max-w-2xl mx-auto bg-white p-6 rounded-xl shadow-lg">
        <h1 className="text-2xl font-bold mb-4 text-gray-800">
          🎬 YouTube Video to Notes
        </h1>

        <input
          type="text"
          className="w-full border border-gray-300 p-2 rounded mb-4"
          placeholder="Paste YouTube video URL here"
          value={videoURL}
          onChange={(e) => setVideoURL(e.target.value)}
        />

        <button
          className={`w-full py-2 px-4 rounded text-white ${
            loading
              ? "bg-gray-400 cursor-not-allowed"
              : "bg-blue-600 hover:bg-blue-700"
          }`}
          onClick={handleProcess}
          disabled={loading || !videoURL}
        >
          {loading ? "Processing..." : "Generate Notes"}
        </button>

        {error && <p className="mt-4 text-red-500 font-medium">{error}</p>}

        {response && (
          <div className="mt-6">
            <h2 className="text-lg font-semibold mb-2">📝 Video Notes:</h2>
            <div className="prose max-w-none bg-gray-100 p-4 rounded">
              <ReactMarkdown>{response.markdown}</ReactMarkdown>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
