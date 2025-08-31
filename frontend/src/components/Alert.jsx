import React from "react";

export default function Alert({ type, message, onClose, isContactError }) {
  if (!message) return null;

  const isSuccess = type === "success";
  const isError = type === "error";
  
  // Color schemes based on type
  const bgColor = isSuccess ? "bg-green-50" : "bg-red-50";
  const borderColor = isSuccess ? "border-green-200" : "border-red-200";
  const textColor = isSuccess ? "text-green-800" : "text-red-800";
  const iconColor = isSuccess ? "text-green-400" : "text-red-400";
  
  return (
    <div className="fixed top-4 left-1/2 transform -translate-x-1/2 z-50 w-full max-w-md animate-fade-in-down">
      <div className={`${bgColor} ${borderColor} border-l-4 p-4 mb-4 rounded-md shadow-lg`} role="alert">
        <div className="flex">
          <div className="flex-shrink-0">
            {isSuccess ? (
              // Success Icon
              <svg className={`h-5 w-5 ${iconColor}`} viewBox="0 0 20 20" fill="currentColor">
                <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clipRule="evenodd" />
              </svg>
            ) : (
              // Error Icon
              <svg className={`h-5 w-5 ${iconColor}`} viewBox="0 0 20 20" fill="currentColor">
                <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clipRule="evenodd" />
              </svg>
            )}
          </div>
          
          <div className="ml-3 flex-1">
            <h3 className={`text-sm font-medium ${textColor}`}>
              {isSuccess ? "Success!" : "Error Encountered"}
            </h3>
            <div className={`mt-2 text-sm ${textColor}`}>
              {isContactError ? (
                <div>
                  <p className="mb-2">{message}</p>
                  <p className="font-semibold">
                    Contact developer at:{" "}
                    <a 
                      href="mailto:ankushshharma@gmail.com" 
                      className="underline hover:no-underline"
                    >
                      ankushshharma@gmail.com
                    </a>
                  </p>
                </div>
              ) : (
                <p>{message}</p>
              )}
            </div>
          </div>
          
          <div className="ml-auto pl-3">
            <div className="-mx-1.5 -my-1.5">
              <button
                onClick={onClose}
                className={`inline-flex rounded-md p-1.5 ${textColor} hover:bg-opacity-20 focus:outline-none focus:ring-2 focus:ring-offset-2 ${isSuccess ? 'focus:ring-green-500 hover:bg-green-100' : 'focus:ring-red-500 hover:bg-red-100'}`}
                aria-label="Close alert"
              >
                <svg className="h-5 w-5" viewBox="0 0 20 20" fill="currentColor">
                  <path fillRule="evenodd" d="M4.293 4.293a1 1 0 011.414 0L10 8.586l4.293-4.293a1 1 0 111.414 1.414L11.414 10l4.293 4.293a1 1 0 01-1.414 1.414L10 11.414l-4.293 4.293a1 1 0 01-1.414-1.414L8.586 10 4.293 5.707a1 1 0 010-1.414z" clipRule="evenodd" />
                </svg>
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}