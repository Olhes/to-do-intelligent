"use client";

import { useEffect, useState } from "react";

export const useInactivity = (timeoutMinutes: number = 5) => {
  const [isInactive, setIsInactive] = useState(false);
  const [key, setKey] = useState(0);

  useEffect(() => {
    let timeoutId: NodeJS.Timeout;

    const resetTimer = () => {
      setIsInactive(false);
      clearTimeout(timeoutId);
      timeoutId = setTimeout(() => {
        setIsInactive(true);
        setKey((prev) => prev + 1);
      }, timeoutMinutes * 60 * 1000);
    };

    const events = ["mousemove", "keydown", "click", "scroll", "touchstart"];

    events.forEach((event) => {
      window.addEventListener(event, resetTimer);
    });

    resetTimer();

    return () => {
      clearTimeout(timeoutId);
      events.forEach((event) => {
        window.removeEventListener(event, resetTimer);
      });
    };
  }, [timeoutMinutes]);

  return { isInactive, inactivityKey: key };
};
