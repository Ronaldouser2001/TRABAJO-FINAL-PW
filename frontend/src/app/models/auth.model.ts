/** Usuario autenticado según el contrato de la API. */
export interface AuthUser {
  id: number;
  full_name: string;
  email: string;
  role: string;
  created_at: string;
}

/** Credenciales para iniciar sesión. */
export interface LoginRequest {
  email: string;
  password: string;
}

/** Datos necesarios para registrar una cuenta. */
export interface RegisterRequest extends LoginRequest {
  full_name: string;
  role: string;
}

/** Sesión devuelta por la API al iniciar sesión o registrarse. */
export interface AuthSession {
  access_token: string;
  token_type: string;
  user: AuthUser;
}
