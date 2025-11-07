import * as data from '../validation.json';

export interface IValidation {
  function: string;
  level: 'error' | 'warning';
  message: string;
}

export interface IValidations {
  validations: IValidation[];
}

export const validations = data as IValidations;

export const validationsByMessage = data.validations.reduce(
  (prev, curr: IValidation) => {
    prev[curr.message] = prev[curr.message] || [];
    prev[curr.message].push(curr);
    return prev;
  },
  {} as Record<string, IValidation[]>
);
