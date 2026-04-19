export interface User {
  id: number;
  username: str;
}

export interface Post {
  id: number;
  content: string;
  created_at: string;
  user_id: number;
  user: User;
}

export interface AuthResponse {
  access_token: string;
  token_type: string;
}