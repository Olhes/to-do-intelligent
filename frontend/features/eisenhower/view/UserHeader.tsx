"use client";

import React from "react";

interface UserHeaderProps {
  username: string;
  userImage?: string;
}
export const UserHeader: React.FC<UserHeaderProps> = ({ username, userImage }) => {
  return (
    <div className="fixed top-32 left-13 z-40 flex items-center gap-4 px-6 py-3">
      {userImage ? (
        <img 
          src={userImage} 
          alt="Profile" 
          className="w-12 h-12 rounded-full"
        />
      ) : (
        <img 
          src="https://www.google.com/favicon.ico" 
          alt="Google" 
          className="w-12 h-12"
        />
      )}
      <div className="user-greeting text-5xl font-bold text-white" style={{ fontFamily: "'Marck Script', cursive" }}>
        Hola {username}!
      </div>
    </div>
  );
};