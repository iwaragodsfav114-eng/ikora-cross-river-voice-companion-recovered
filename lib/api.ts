/** API boundary recovered from the APK bundle. Keep credentials/session handling server-side. */
export const API_BASE_URL = 'https://ikora-i6kftzj9.manus.space';

export type CompanionMode = 'daily-routine' | 'farmer-extension-agent' | 'health-notes';

export async function askCompanion(input: { text: string; mode: CompanionMode }) {
  // The APK contains an API client and the /api/ikora/health-sync route.
  // The exact request contract was not present as readable source, so this is intentionally explicit.
  const response = await fetch(`${API_BASE_URL}/api/ikora/health-sync`, {
    method: 'POST', headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(input),
  });
  if (!response.ok) throw new Error(`Ikora API request failed: ${response.status}`);
  return response.json() as Promise<{ answer?: string; id?: string }>;
}
