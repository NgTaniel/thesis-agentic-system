
const SERVER_BASE = 'http://localhost:8000'

export type Verdict = Record<string, boolean | string | string[] | null>

export interface HistoryEntry {
  role: "agent" | "student";
  text: string;
  stage: string;
}

export interface ProjectResponse {
  thread_id: string;
  stage: string | null;
  question: string | null;
  verdict: Verdict | null;
  verdicts: Record<string, Verdict>;
  attempts: number;
  artefacts: Record<string, string>;
  complete: boolean;
  stage_complete: boolean;
  placeholder: string;
  intro: string;
  history: HistoryEntry[];
  project_complete: boolean;
}

export interface ProjectSummary {
  thread_id: string;
  name: string;
  created_at: string;
}

async function json<T>(res: Response): Promise<T> {
  if (!res.ok) {
    throw new Error(`${res.status} ${await res.text()}`)
  }

  return res.json()
}

// user creates their project thread
export const createProject = () => {
  return fetch(
    `${SERVER_BASE}/projects`, { method: 'POST'}
  ).then(json<ProjectResponse>)

}

// user submits their answer in the project thread
export const submitAnswer = (threadId: string, answer: string) => {
  return fetch(
    `${SERVER_BASE}/projects/${threadId}/answer`, { 
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ answer })
    }
  ).then(json<ProjectResponse>)
}

// accessing the specific project thread
export const getProject = (threadId: string) => {
  return fetch(
    `${SERVER_BASE}/projects/${threadId}`,
  ).then(json<ProjectResponse>)
}

// user navigates across completed project thread
export const navigateStage = (threadId: string, stage: string) => {
  return fetch(
    `${SERVER_BASE}/projects/${threadId}/goto/${stage}`, { method: 'POST' }
  ).then(json<ProjectResponse>)
}

// for the sidebar thread lists
export const getProjectList = () => {
  return fetch(
    `${SERVER_BASE}/projects`,
  ).then(json<ProjectSummary[]>)
}