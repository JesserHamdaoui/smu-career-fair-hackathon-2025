import { useAuth } from "../hooks/useAuth";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { useNavigate } from "react-router-dom";

export default function DashboardPage() {
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  const handleLogout = async () => {
    await logout();
    navigate("/login");
  };

  return (
    <div className="min-h-screen bg-linear-to-br from-gray-50 to-gray-100">
      <nav className="bg-white/80 backdrop-blur-md shadow-md border-b-2 border-gray-200 sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-20">
            <div className="flex items-center gap-3">
              <div className="w-10 h-10 bg-gray-900 rounded-xl flex items-center justify-center shadow-lg">
                <svg
                  className="w-6 h-6 text-white"
                  fill="none"
                  stroke="currentColor"
                  viewBox="0 0 24 24"
                >
                  <path
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    strokeWidth={2}
                    d="M21 13.255A23.931 23.931 0 0112 15c-3.183 0-6.22-.62-9-1.745M16 6V4a2 2 0 00-2-2h-4a2 2 0 00-2 2v2m4 6h.01M5 20h14a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"
                  />
                </svg>
              </div>
              <h1 className="text-2xl font-bold text-gray-900 tracking-tight">
                SMU Career Fair
              </h1>
            </div>
            <div className="flex items-center gap-6">
              <div className="hidden sm:flex items-center gap-3 px-4 py-2 bg-gray-100 rounded-xl">
                <div className="w-8 h-8 bg-gray-900 rounded-lg flex items-center justify-center">
                  <span className="text-white text-sm font-bold">
                    {user?.full_name?.[0] || "U"}
                  </span>
                </div>
                <span className="text-sm font-medium text-gray-700">
                  {user?.email}
                </span>
              </div>
              <Button
                variant="destructive"
                onClick={handleLogout}
                className="font-medium transition-colors"
              >
                Logout
              </Button>
            </div>
          </div>
        </div>
      </nav>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <div className="mb-12">
          <h2 className="text-4xl font-bold text-gray-900 mb-3 tracking-tight">
            Welcome back, {user?.full_name}! 👋
          </h2>
          <p className="text-gray-600 text-lg">
            Here's your dashboard overview
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
          <Card className="shadow-xl hover:shadow-2xl transition-all duration-300 border border-gray-200 bg-white/80 backdrop-blur-sm">
            <CardContent className="p-8">
              <div className="flex flex-col gap-4">
                <div className="w-14 h-14 bg-linear-to-br from-gray-100 to-gray-200 rounded-2xl flex items-center justify-center shadow-md">
                  <svg
                    className="w-7 h-7 text-gray-900"
                    fill="none"
                    stroke="currentColor"
                    viewBox="0 0 24 24"
                  >
                    <path
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      strokeWidth={2}
                      d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"
                    />
                  </svg>
                </div>
                <div>
                  <p className="text-sm font-medium text-gray-500 uppercase tracking-wide">
                    Account Status
                  </p>
                  <p className="text-2xl font-bold text-gray-900 mt-1">
                    {user?.is_verified ? "Verified" : "Not Verified"}
                  </p>
                </div>
              </div>
            </CardContent>
          </Card>

          <Card className="shadow-xl hover:shadow-2xl transition-all duration-300 border border-gray-200 bg-white/80 backdrop-blur-sm">
            <CardContent className="p-8">
              <div className="flex flex-col gap-4">
                <div className="w-14 h-14 bg-linear-to-br from-gray-100 to-gray-200 rounded-2xl flex items-center justify-center shadow-md">
                  <svg
                    className="w-7 h-7 text-gray-900"
                    fill="none"
                    stroke="currentColor"
                    viewBox="0 0 24 24"
                  >
                    <path
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      strokeWidth={2}
                      d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"
                    />
                  </svg>
                </div>
                <div>
                  <p className="text-sm font-medium text-gray-500 uppercase tracking-wide">
                    Account Active
                  </p>
                  <p className="text-2xl font-bold text-gray-900 mt-1">
                    {user?.is_active ? "Yes" : "No"}
                  </p>
                </div>
              </div>
            </CardContent>
          </Card>

          <Card className="shadow-xl hover:shadow-2xl transition-all duration-300 border border-gray-200 bg-white/80 backdrop-blur-sm">
            <CardContent className="p-8">
              <div className="flex flex-col gap-4">
                <div className="w-14 h-14 bg-linear-to-br from-gray-100 to-gray-200 rounded-2xl flex items-center justify-center shadow-md">
                  <svg
                    className="w-7 h-7 text-gray-900"
                    fill="none"
                    stroke="currentColor"
                    viewBox="0 0 24 24"
                  >
                    <path
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      strokeWidth={2}
                      d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z"
                    />
                  </svg>
                </div>
                <div>
                  <p className="text-sm font-medium text-gray-500 uppercase tracking-wide">
                    Member Since
                  </p>
                  <p className="text-2xl font-bold text-gray-900 mt-1">
                    {new Date(user?.created_at || "").toLocaleDateString()}
                  </p>
                </div>
              </div>
            </CardContent>
          </Card>
        </div>

        {!user?.is_verified && (
          <Card className="mt-10 border-l-4 border-gray-800 shadow-xl bg-white/80 backdrop-blur-sm">
            <CardContent className="p-8">
              <div className="flex items-start gap-5">
                <div className="w-12 h-12 bg-gray-900 rounded-xl flex items-center justify-center shrink-0 shadow-lg">
                  <svg
                    className="w-6 h-6 text-white"
                    fill="none"
                    stroke="currentColor"
                    viewBox="0 0 24 24"
                  >
                    <path
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      strokeWidth={2}
                      d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z"
                    />
                  </svg>
                </div>
                <div className="flex-1">
                  <h3 className="text-xl font-bold text-gray-900 mb-2">
                    Email Verification Required
                  </h3>
                  <p className="text-gray-600 leading-relaxed">
                    Please check your email and verify your account to access
                    all features. Didn't receive the email?
                  </p>
                  <Button
                    size="sm"
                    className="mt-4 font-medium bg-gray-900 text-white hover:bg-gray-800"
                  >
                    Resend verification email
                  </Button>
                </div>
              </div>
            </CardContent>
          </Card>
        )}
      </div>
    </div>
  );
}
