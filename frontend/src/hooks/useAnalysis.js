import { useCallback, useEffect, useRef, useState } from "react";
import { analyzeFeedback } from "../api/client";

export function useAnalysis() {
  const [data, setData] = useState(null);
  const [error, setError] = useState("");
  const [status, setStatus] = useState("idle");
  const controllerRef = useRef(null);

  useEffect(() => () => controllerRef.current?.abort(), []);

  const run = useCallback(async (items) => {
    controllerRef.current?.abort();
    const controller = new AbortController();
    controllerRef.current = controller;
    setStatus("loading");
    setError("");

    try {
      const result = await analyzeFeedback(items, controller.signal);
      setData(result);
      setStatus("success");
    } catch (requestError) {
      if (requestError.name === "AbortError") return;
      setError(requestError.message);
      setStatus("error");
    }
  }, []);

  return { data, error, status, run };
}

