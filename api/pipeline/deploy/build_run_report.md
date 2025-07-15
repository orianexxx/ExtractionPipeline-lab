# Build and Run Report
Generated: Tue Jul 15 08:33:22 AM CEST 2025

## Executive Summary
This report captures the results of building and running the extraction pipeline components.

## Test Results Summary

### api Python venv setup
**Status:** ✅ SUCCESS
**Details:** Virtual environment created and dependencies installed
**Timestamp:** Tue Jul 15 08:33:34 AM CEST 2025

### core-pipeline Python venv setup
**Status:** ✅ SUCCESS
**Details:** Virtual environment created and dependencies installed
**Timestamp:** Tue Jul 15 08:35:22 AM CEST 2025

### C++ Binary Build
**Status:** ❌ FAILED
**Details:** Some C++ projects failed to build. See /home/quantium/labs/oriane/ExtractionPipeline/build_logs/cpp_build_20250715_083322.log for details.
**Timestamp:** Tue Jul 15 08:35:22 AM CEST 2025

### Docker Compose Startup
**Status:** ❌ FAILED
**Details:** Could not start Docker Compose services. See /home/quantium/labs/oriane/ExtractionPipeline/build_logs/docker_compose_20250715_083322.log for details.
**Timestamp:** Tue Jul 15 08:35:22 AM CEST 2025

### make extract
**Status:** ❌ FAILED
**Details:** Command failed or timed out. See /home/quantium/labs/oriane/ExtractionPipeline/build_logs/make_extract_20250715_083322.log
**Timestamp:** Tue Jul 15 08:35:25 AM CEST 2025

### make test
**Status:** ❌ FAILED
**Details:** Command failed or timed out. See /home/quantium/labs/oriane/ExtractionPipeline/build_logs/make_test_20250715_083322.log
**Timestamp:** Tue Jul 15 08:35:26 AM CEST 2025

### entrypoint.py --help
**Status:** ✅ SUCCESS
**Details:** Help command executed successfully
**Timestamp:** Tue Jul 15 08:35:31 AM CEST 2025

## Build Logs
All build logs are stored in: `/home/quantium/labs/oriane/ExtractionPipeline/build_logs`

## Generated Files
- Build log: `/home/quantium/labs/oriane/ExtractionPipeline/build_logs/build_run_20250715_083322.log`
- C++ build log: `/home/quantium/labs/oriane/ExtractionPipeline/build_logs/cpp_build_20250715_083322.log`
- C++ compile times: `/home/quantium/labs/oriane/ExtractionPipeline/build_logs/cpp_compile_times_20250715_083322.log`
- Docker logs: `/home/quantium/labs/oriane/ExtractionPipeline/build_logs/docker_compose_20250715_083322.log`

## Summary
Build and run validation completed at Tue Jul 15 08:35:31 AM CEST 2025

