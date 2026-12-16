// Demo "ops" layer. The server status is SIMULATED so the video is reproducible.
// Replace checkHealth with a real request, e.g. fetch(`https://${server}/health`).

export async function checkHealth(server: string) {
  const simulated = { "production-api": 503 } as Record<string, number>;
  const http_status = simulated[server] ?? 200;
  return {
    server,
    status: http_status === 200 ? "UP" : "DOWN",
    http_status,
  };
}

const GUIDES: Record<number, string[]> = {
  503: [
    "Check application logs",
    "Verify database connectivity",
    "Check resource utilization (CPU / memory)",
    "Review recent deployments",
  ],
  500: ["Check application logs", "Look for unhandled exceptions"],
};

export async function getGuide(status_code: number) {
  return {
    status_code,
    recommendations: GUIDES[status_code] ?? ["Check application logs"],
  };
}
