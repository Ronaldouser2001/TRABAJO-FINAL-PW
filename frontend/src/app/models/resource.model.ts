/** Datos que el frontend envía a la API para crear un recurso. */
export interface ResourceCreate {
  title: string;
  description: string;
  university: string;
  category: string;
  file_url: string | null;
}

/** Recurso tal como lo devuelve la API, con su identificador y fecha. */
export interface ResourceResponse extends ResourceCreate {
  id: number;
  created_at: string;
}

/** Campos editables de un recurso; la actualización puede ser parcial. */
export type ResourceUpdate = Partial<ResourceCreate>;
