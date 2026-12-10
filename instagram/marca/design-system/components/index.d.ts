export interface TagProps { variant?: 'tiffany' | 'verde' | 'contorno'; children: string }
export interface MarcaTextoProps { forma?: 'reto' | 'pilula'; children: string }
export interface FilaDePessoasProps { total?: number; preenchidas?: number; largura?: number }
export interface PictogramaDegradeProps { largura?: number }
export interface GradeDePontosProps { total?: number; preenchidos?: number; forma?: 'ponto' | 'quadrado'; largura?: number }
export interface VennProps { cima: string; baixo: string; centro: string; tom?: 'claro' | 'escuro'; largura?: number }
export interface CartaoDeDadoProps { numero: string; unidade?: string; titulo?: string; fonte?: string; tom?: 'branco' | 'tiffany' | 'verde'; children: string }
