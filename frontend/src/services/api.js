
export const API_BASE = 'https://krikbuzz-live-1-5cje.onrender.com';

export async function api(path, body, token) {
  const res = await fetch(API_BASE + '/api' + path, {
    method: body ? 'POST' : 'GET',
    headers: {
      'Content-Type': 'application/json',
      ...(token && { Authorization: 'Bearer ' + token })
    },
    body: body && JSON.stringify(body),
  });

  const data = await res.json().catch(() => ({}));

  if (!res.ok) {
    throw new Error(
      typeof data.detail === 'string'
        ? data.detail
        : 'Check what you entered and try again'
    );
  }

  return data;
}
