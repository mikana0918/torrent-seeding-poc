module.exports = {
  apps: [
    {
      name: "seeder",
      script: "./seeder.js",             // Your script file
      watch: false,                    // Disable watch unless needed
      autorestart: true,               // Auto-restart on crash
      instances: 1,                    // Single instance (or use 'max' for all CPUs)
      max_memory_restart: "500M",      // Restart if memory exceeds 500MB
      env: {
        NODE_ENV: "production"
      },
      out_file: "./logs/out.log",      // Stdout log file
      error_file: "./logs/error.log",  // Stderr log file
      merge_logs: true,                // Merge stdout and stderr
    }
  ]
};