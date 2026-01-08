/**
 * playwright.config.ts
 *
 * Configuration file for Playwright E2E tests.
 * Defines test directory, timeouts, browser settings, and base URL for the frontend.
 *
 * Documentation:
 * https://playwright.dev/docs/test-configuration
 *
 * Author: Carolina Steadham
 * Date: 2026-01-06
 */

import { defineConfig, devices } from '@playwright/test';

export default defineConfig({
  // Test directory containing E2E test files
  testDir: './tests/e2e',
  
  // Maximum time one test can run (30 seconds)
  timeout: 30000,
  
  // Run tests in parallel
  fullyParallel: true,
  
  // Fail the build on CI if you accidentally left test.only in the source code
  forbidOnly: !!process.env.CI,
  
  // Retry on CI only
  retries: process.env.CI ? 2 : 0,
  
  // Reporter to use
  reporter: 'html',
  
  // Shared settings for all tests
  use: {
    // Base URL for all tests
    baseURL: 'http://localhost:3000',
    
    // Collect trace on test failure
    trace: 'on-first-retry',
    
    // Take screenshot only on failure
    screenshot: 'only-on-failure',
  },

  // Configure projects for major browsers
  projects: [
    {
      name: 'chromium',
      use: { ...devices['Desktop Chrome'] },
    },
  ],
});