/**
 * Iris.ts
 * 
 * Type definitions for Iris prediction API
 * 
 * Author: Carolina Steadham
 * Date: 2026-01-06
 */

/**
 * Request payload for Iris prediction
 */
export interface IrisRequest {
  sepal_length: number;
  sepal_width: number;
  petal_length: number;
  petal_width: number;
}

/**
 * Response from Iris prediction API
 */
export interface IrisResponse {
  prediction: number;      // Class index (0, 1, or 2)
  class_name: string;      // Species name (setosa, versicolor, or virginica)
}

export{};