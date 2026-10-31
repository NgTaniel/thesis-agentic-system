
const SERVER_BASE = 'http://localhost:8000'

export type Verdict = Record<string, boolean | string | string[] | null>

export interface ProjectResponse {
  thread_id: string;
  stage: string | null;
  question: string | null;
  verdict: Verdict | null;
  attempts: number;
  artefacts: Record<string, string>;
  complete: boolean;
}

async function json<T>(res: Response): Promise<T> {
  if (!res.ok) {
    throw new Error(`${res.status} ${await res.text()}`)
  }

  return res.json()
}

export const createProject = () => {
  return fetch(
    `${SERVER_BASE}/projects`, { method: 'POST'}
  ).then(json<ProjectResponse>)

}

export const submitAnswer = (threadId: string, answer: string) => {
  return fetch(
    `${SERVER_BASE}/projects/${threadId}/answer`, { 
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ answer })
    }
  ).then(json<ProjectResponse>)
}

export const getProject = (threadId: string) => {
  return fetch(
    `${SERVER_BASE}/projects/${threadId}`,
  ).then(json<ProjectResponse>)
}