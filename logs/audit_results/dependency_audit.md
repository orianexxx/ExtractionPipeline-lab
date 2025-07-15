# Dependency Audit Report

This report provides a comprehensive overview of all dependencies, their security status, and licensing information.

**Generated on:** $(date)
**Project:** $(basename "${SCRIPT_DIR}")

## Executive Summary

- **Python Dependencies:** Found in consolidated requirements
- **C++ Dependencies:** Extracted from CMakeLists.txt files
- **Docker Images:** Extracted from Dockerfile(s)
- **Terraform Resources:** Extracted from .tf files
- **Node.js Dependencies:** Audited from package.json files

## Dependency Inventory

### Python Dependencies

| Package | Version | License | CVE Status |
|---------|---------|---------|------------|
| aiofiles | 22.0.0 | TBD | TBD |
| aiofiles | 23.0.0 | TBD | TBD |
| aioredis | 2.0.0 | TBD | TBD |
| asyncio-mqtt | 0.11.0 | TBD | TBD |
| black | 23.0.0 | TBD | TBD |
| boto3 | 3 | TBD | TBD |
| click | 8.1 | TBD | TBD |
| einops | 0.8 | TBD | TBD |
| --extra-index-url https://download.pytorch.org/whl/cu121 | 121 | TBD | TBD |
| fastapi | 0.104.0 | TBD | TBD |
| flake8 | 8 | TBD | TBD |
| httpx | 0.24.0 | TBD | TBD |
| httpx | 0.25.0 | TBD | TBD |
| imagehash | 4.3.1 | TBD | TBD |
| ipdb | 0.13.0 | TBD | TBD |
| ipython | 8.0.0 | TBD | TBD |
| isort | 5.12.0 | TBD | TBD |
| jmespath | 1.0.0 | TBD | TBD |
| jmespath | 1.0.0 | TBD | TBD |
| jmespath | 1.0.0 | TBD | TBD |
| memory-profiler | 0.60.0 | TBD | TBD |
| mypy | 1.0.0 | TBD | TBD |
| numpy | 1.26 | TBD | TBD |
| numpy | 1.26 | TBD | TBD |
| numpy | 1.26 | TBD | TBD |
| opencv-python-headless | 4.10 | TBD | TBD |
| passlib[bcrypt] | 1.7.4 | TBD | TBD |
| pillow | 10.2 | TBD | TBD |
| pre-commit | 3.0.0 | TBD | TBD |
| prometheus-client | 0.16.0 | TBD | TBD |
| psutil | 5.9.8 | TBD | TBD |
| psutil | 5.9.8 | TBD | TBD |
| psycopg2-binary | 2 | TBD | TBD |
| psycopg2-binary | 2 | TBD | TBD |
| pydantic | 2.4.0 | TBD | TBD |
| pynvml | 11.5.0 | TBD | TBD |
| pytest | 7.0.0 | TBD | TBD |
| pytest | 7.0.0 | TBD | TBD |
| pytest-asyncio | 0.21.0 | TBD | TBD |
| pytest-asyncio | 0.21.0 | TBD | TBD |
| pytest-cov | 4.0.0 | TBD | TBD |
| pytest-mock | 3.10.0 | TBD | TBD |
| pytest-mock | 3.6.0 | TBD | TBD |
| python-dotenv | 1.0 | TBD | TBD |
| python-dotenv | 1.0.0 | TBD | TBD |
| python-dotenv | 1.0 | TBD | TBD |
| python-jose[cryptography] | 3.3.0 | TBD | TBD |
| python-multipart | 0.0.6 | TBD | TBD |
| qdrant-client[grpc] | 1.14 | TBD | TBD |
| qdrant-client[grpc] | 1.14 | TBD | TBD |
| redis | 5.0.0 | TBD | TBD |
| requests | 2.31.0 | TBD | TBD |
| rich | 13.0.0 | TBD | TBD |
| rich | 13.7 | TBD | TBD |
| -r requirements.txt | Not specified | TBD | TBD |
| safetensors | 0.4 | TBD | TBD |
| scenedetect[opencv] | 0.6.2 | TBD | TBD |
| sentence-transformers | 3.3 | TBD | TBD |
| sphinx | 6.0.0 | TBD | TBD |
| sphinx-rtd-theme | 1.2.0 | TBD | TBD |
| structlog | 23.0.0 | TBD | TBD |
| timm | 0.9 | TBD | TBD |
| torch | 2.3.0 | TBD | TBD |
| torchvision | 0.18.0 | TBD | TBD |
| tqdm | 4.66 | TBD | TBD |
| tqdm | 4.66 | TBD | TBD |
| transformers | 4.50.0 | TBD | TBD |
| uvicorn[standard] | 0.24.0 | TBD | TBD |

### C++ Dependencies
```cmake
# C++ Dependencies from CMakeLists.txt
# Generated on Tue Jul 15 08:40:46 AM CEST 2025

# From: /home/quantium/labs/oriane/ExtractionPipeline/core/cpp/test/CMakeLists.txt
find_package(CUDAToolkit REQUIRED)
find_package(PkgConfig REQUIRED)
target_link_libraries(app
# With find_package(CUDAToolkit), you can link against imported targets like CUDA::cudart
target_link_libraries(app PRIVATE CUDA::cudart) # Link the CUDA runtime

# From: /home/quantium/labs/oriane/ExtractionPipeline/core/cpp/crop/CMakeLists.txt
find_package(CUDAToolkit REQUIRED)
find_package(PkgConfig REQUIRED)
target_link_libraries(app PRIVATE

```

### Docker Base Images
```dockerfile
# Docker Base Images
# Generated on Tue Jul 15 08:40:47 AM CEST 2025

# From: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/Dockerfile
nvidia/cuda:12.4.1-devel-ubuntu22.04

# From: /home/quantium/labs/oriane/ExtractionPipeline/core/cpp/Dockerfile
nvidia/cuda:12.4.1-devel-ubuntu22.04

# From: /home/quantium/labs/oriane/ExtractionPipeline/Dockerfile.gpu
nvidia/cuda:12.4.1-devel-ubuntu22.04

# From: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/deploy/docker/Dockerfile
ubuntu:22.04 as base
base as dev
base as prod

# From: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/deploy/docker/Dockerfile.test
python:3.9-slim

# From: /home/quantium/labs/oriane/ExtractionPipeline/api/search/Dockerfile
nvidia/cuda:12.4.1-devel-ubuntu22.04 as base
base as ffmpeg-builder
base as application

# From: /home/quantium/labs/oriane/ExtractionPipeline/api/search/Dockerfile.test
python:3.9-slim

# From: /home/quantium/labs/oriane/ExtractionPipeline/api/search/Dockerfile2
nvidia/cuda:12.4.1-devel-ubuntu22.04 as base
base as ffmpeg-builder
base as application

```

### Terraform Resources
```hcl
# Terraform AMIs and Images
# Generated on Tue Jul 15 08:40:47 AM CEST 2025

# From: /home/quantium/labs/oriane/ExtractionPipeline/terraform/provider.tf
source  = "hashicorp/aws"

# From: /home/quantium/labs/oriane/ExtractionPipeline/terraform/iam.tf
resources = [
resources = [

# From: /home/quantium/labs/oriane/ExtractionPipeline/terraform/variables.tf

# From: /home/quantium/labs/oriane/ExtractionPipeline/terraform/ssm.tf

# From: /home/quantium/labs/oriane/ExtractionPipeline/terraform/security.tf

# From: /home/quantium/labs/oriane/ExtractionPipeline/terraform/main.tf
image      = "${aws_ecr_repository.pipeline.repository_url}:latest"
resourceRequirements = [{type="GPU",value="1"}]

# From: /home/quantium/labs/oriane/ExtractionPipeline/terraform/ecr.tf

```

## Security Audit Results

### Python Security Audit
# Python Security Audit Results
# Generated on Tue Jul 15 08:40:47 AM CEST 2025

## pip-audit Results
```
ERROR:pip_audit._virtual_env:internal pip failure: ERROR: Could not open requirements file: [Errno 2] No such file or directory: '/home/quantium/labs/oriane/ExtractionPipeline/audit_results/temp/requirements.txt'

ERROR:pip_audit._cli:Failed to install packages: ['/tmp/tmpt8sqqkp7/bin/python3.12', '-m', 'pip', 'install', '--no-input', '--keyring-provider=subprocess', '--dry-run', '--report', '/tmp/tmpp375qpr7/tmp68sap_rz', '-r', '/home/quantium/labs/oriane/ExtractionPipeline/audit_results/temp/consolidated_requirements.txt']
```

## Safety Check Results
```


[33m[1m+===========================================================================================================================================================================================+[0m


[31m[1mDEPRECATED: [0m[33m[1mthis command (`check`) has been DEPRECATED, and will be unsupported beyond 01 June 2024.[0m


[32mWe highly encourage switching to the new [0m[32m[1m`scan`[0m[32m command which is easier to use, more powerful, and can be set up to mimic the deprecated command if required.[0m


[33m[1m+===========================================================================================================================================================================================+[0m


+==============================================================================+

                               /$$$$$$            /$$
                              /$$__  $$          | $$
           /$$$$$$$  /$$$$$$ | $$  \__//$$$$$$  /$$$$$$   /$$   /$$
          /$$_____/ |____  $$| $$$$   /$$__  $$|_  $$_/  | $$  | $$
         |  $$$$$$   /$$$$$$$| $$_/  | $$$$$$$$  | $$    | $$  | $$
          \____  $$ /$$__  $$| $$    | $$_____/  | $$ /$$| $$  | $$
          /$$$$$$$/|  $$$$$$$| $$    |  $$$$$$$  |  $$$$/|  $$$$$$$
         |_______/  \_______/|__/     \_______/   \___/   \____  $$
                                                          /$$  | $$
                                                         |  $$$$$$/
  by safetycli.com                                        \______/

+==============================================================================+

 [1mANNOUNCEMENTS[0m 

[33m  * Warning: aiofiles, aioredis, asyncio-mqtt, black, boto3, click, einops,[0m 
[33m    fastapi, flake8, httpx, imagehash, ipdb, ipython, isort, memory-profiler,[0m 
[33m    mypy, numpy, opencv-python-headless, passlib, pillow, pre-commit,[0m 
[33m    prometheus-client, psutil, pydantic, pytest, pytest-asyncio, pytest-cov,[0m 
[33m    pytest-mock, python-dotenv, python-jose, python-multipart, qdrant-client,[0m 
[33m    redis, requests, rich, safetensors, scenedetect, sentence-transformers,[0m 
[33m    sphinx, sphinx-rtd-theme, structlog, timm, tqdm and uvicorn are unpinned.[0m 
[33m    Safety by default does not report on potential vulnerabilities in unpinned[0m 
[33m    packages. It is recommended to pin your dependencies unless this is a[0m 
[33m    library meant for distribution. To learn more about reporting these,[0m 
[33m    specifier range handling, and options for scanning unpinned packages visit[0m 
[33m    https://docs.pyup.io/docs/safety-range-specs[0m 

+==============================================================================+

 [1mREPORT[0m 

  Safety [1mv3.6.0[0m is scanning for [1mVulnerabilities[0m[1m...[0m
[1m  Scanning dependencies[0m in your [1mfiles:[0m

  -> /home/quantium/labs/oriane/ExtractionPipeline/audit_results/temp/consolidat
  ed_requirements.txt

  Using [1mopen-source vulnerability database[0m
[1m  Found and scanned 50 packages[0m
  Timestamp [1m2025-07-15 08:40:56[0m
[1m  2[0m[1m vulnerabilities reported[0m
[1m  13[0m[1m vulnerabilities ignored[0m

+==============================================================================+
 [1mVULNERABILITIES REPORTED[0m 
+==============================================================================+

[33m-> Warning: 1 known vulnerability matches the tqdm versions that could be[0m 
[33m   installed from your specifiers: tqdm<5.0,>=4.66, tqdm>=4.66 (unpinned).[0m 
[33m   These vulnerabilities are not reported by default. To report these[0m 
[33m   vulnerabilities set 'ignore-unpinned-requirements' to False under 'security'[0m 
[33m   in your policy file. See https://docs.pyup.io/docs/safety-20-policy-file for[0m 
[33m   more information.[0m 
[33m   It is recommended to pin your dependencies unless this is a library meant[0m 
[33m   for distribution. To learn more about reporting these, specifier range[0m 
[33m   handling, and options for scanning unpinned packages visit[0m 
[33m   https://docs.pyup.io/docs/safety-range-specs[0m 

[33m-> Warning: 1 known vulnerability matches the requests versions that could be[0m 
[33m   installed from your specifier: requests<3.0.0,>=2.31.0 (unpinned). These[0m 
[33m   vulnerabilities are not reported by default. To report these vulnerabilities[0m 
[33m   set 'ignore-unpinned-requirements' to False under 'security' in your policy[0m 
[33m   file. See https://docs.pyup.io/docs/safety-20-policy-file for more[0m 
[33m   information.[0m 
[33m   It is recommended to pin your dependencies unless this is a library meant[0m 
[33m   for distribution. To learn more about reporting these, specifier range[0m 
[33m   handling, and options for scanning unpinned packages visit[0m 
[33m   https://docs.pyup.io/docs/safety-range-specs[0m 

[33m-> Warning: 2 known vulnerabilities match the python-multipart versions that[0m 
[33m   could be installed from your specifier: python-multipart<1.0.0,>=0.0.6[0m 
[33m   (unpinned). These vulnerabilities are not reported by default. To report[0m 
[33m   these vulnerabilities set 'ignore-unpinned-requirements' to False under[0m 
[33m   'security' in your policy file. See[0m 
[33m   https://docs.pyup.io/docs/safety-20-policy-file for more information.[0m 
[33m   It is recommended to pin your dependencies unless this is a library meant[0m 
[33m   for distribution. To learn more about reporting these, specifier range[0m 
[33m   handling, and options for scanning unpinned packages visit[0m 
[33m   https://docs.pyup.io/docs/safety-range-specs[0m 

[33m-> Warning: 2 known vulnerabilities match the python-jose versions that could[0m 
[33m   be installed from your specifier: python-jose[cryptography]<4.0.0,>=3.3.0[0m 
[33m   (unpinned). These vulnerabilities are not reported by default. To report[0m 
[33m   these vulnerabilities set 'ignore-unpinned-requirements' to False under[0m 
[33m   'security' in your policy file. See[0m 
[33m   https://docs.pyup.io/docs/safety-20-policy-file for more information.[0m 
[33m   It is recommended to pin your dependencies unless this is a library meant[0m 
[33m   for distribution. To learn more about reporting these, specifier range[0m 
[33m   handling, and options for scanning unpinned packages visit[0m 
[33m   https://docs.pyup.io/docs/safety-range-specs[0m 

[33m-> Warning: 1 known vulnerability matches the pillow versions that could be[0m 
[33m   installed from your specifier: pillow>=10.2 (unpinned). These[0m 
[33m   vulnerabilities are not reported by default. To report these vulnerabilities[0m 
[33m   set 'ignore-unpinned-requirements' to False under 'security' in your policy[0m 
[33m   file. See https://docs.pyup.io/docs/safety-20-policy-file for more[0m 
[33m   information.[0m 
[33m   It is recommended to pin your dependencies unless this is a library meant[0m 
[33m   for distribution. To learn more about reporting these, specifier range[0m 
[33m   handling, and options for scanning unpinned packages visit[0m 
[33m   https://docs.pyup.io/docs/safety-range-specs[0m 

[33m-> Warning: 2 known vulnerabilities match the ipython versions that could be[0m 
[33m   installed from your specifier: ipython<9.0.0,>=8.0.0 (unpinned). These[0m 
[33m   vulnerabilities are not reported by default. To report these vulnerabilities[0m 
[33m   set 'ignore-unpinned-requirements' to False under 'security' in your policy[0m 
[33m   file. See https://docs.pyup.io/docs/safety-20-policy-file for more[0m 
[33m   information.[0m 
[33m   It is recommended to pin your dependencies unless this is a library meant[0m 
[33m   for distribution. To learn more about reporting these, specifier range[0m 
[33m   handling, and options for scanning unpinned packages visit[0m 
[33m   https://docs.pyup.io/docs/safety-range-specs[0m 

[33m-> Warning: 2 known vulnerabilities match the fastapi versions that could be[0m 
[33m   installed from your specifier: fastapi<1.0.0,>=0.104.0 (unpinned). These[0m 
[33m   vulnerabilities are not reported by default. To report these vulnerabilities[0m 
[33m   set 'ignore-unpinned-requirements' to False under 'security' in your policy[0m 
[33m   file. See https://docs.pyup.io/docs/safety-20-policy-file for more[0m 
[33m   information.[0m 
[33m   It is recommended to pin your dependencies unless this is a library meant[0m 
[33m   for distribution. To learn more about reporting these, specifier range[0m 
[33m   handling, and options for scanning unpinned packages visit[0m 
[33m   https://docs.pyup.io/docs/safety-range-specs[0m 

[33m-> Warning: 1 known vulnerability matches the black versions that could be[0m 
[33m   installed from your specifier: black<24.0.0,>=23.0.0 (unpinned). These[0m 
[33m   vulnerabilities are not reported by default. To report these vulnerabilities[0m 
[33m   set 'ignore-unpinned-requirements' to False under 'security' in your policy[0m 
[33m   file. See https://docs.pyup.io/docs/safety-20-policy-file for more[0m 
[33m   information.[0m 
[33m   It is recommended to pin your dependencies unless this is a library meant[0m 
[33m   for distribution. To learn more about reporting these, specifier range[0m 
[33m   handling, and options for scanning unpinned packages visit[0m 
[33m   https://docs.pyup.io/docs/safety-range-specs[0m 

[31m-> Vulnerability found in torch version 2.3.0+cu121[0m
[1m   Vulnerability ID: [0m76769
[1m   Affected spec: [0m<=2.6.0
[1m   ADVISORY: [0m*Disputed* A vulnerability, which was classified as
   problematic, was found in PyTorch 2.6.0. Affected is the function...
[1m   CVE-2025-3730[0m
[1m   For more information about this vulnerability, visit
   [0mhttps://data.safetycli.com/v/76769/97c[0m
   To ignore this vulnerability, use PyUp vulnerability id 76769 in safety’s
   ignore command-line argument or add the ignore to your safety policy file.


[31m-> Vulnerability found in torch version 2.3.0+cu121[0m
[1m   Vulnerability ID: [0m76771
[1m   Affected spec: [0m<2.6.0
[1m   ADVISORY: [0mPyTorch is a Python package that provides tensor
   computation with strong GPU acceleration and deep neural networks built...
[1m   CVE-2025-32434[0m
[1m   For more information about this vulnerability, visit
   [0mhttps://data.safetycli.com/v/76771/97c[0m
   To ignore this vulnerability, use PyUp vulnerability id 76771 in safety’s
   ignore command-line argument or add the ignore to your safety policy file.


+==============================================================================+
   [32m[1mREMEDIATIONS[0m

  2 vulnerabilities were reported in 1 package. For detailed remediation & 
  fix recommendations, upgrade to a commercial license. 

+==============================================================================+

 Scan was completed. 2 vulnerabilities were reported. 13 vulnerabilities from 8 
 packages were ignored. 

+==============================================================================+[0m


[33m[1m+===========================================================================================================================================================================================+[0m


[31m[1mDEPRECATED: [0m[33m[1mthis command (`check`) has been DEPRECATED, and will be unsupported beyond 01 June 2024.[0m


[32mWe highly encourage switching to the new [0m[32m[1m`scan`[0m[32m command which is easier to use, more powerful, and can be set up to mimic the deprecated command if required.[0m


[33m[1m+===========================================================================================================================================================================================+[0m


```


### Node.js Security Audit
# NPM Security Audit Results
# Generated on Tue Jul 15 08:40:56 AM CEST 2025

## Audit for: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/package.json
```
No package-lock.json found. Creating one for audit...
found 0 vulnerabilities
```


## License Information
# License Check Results
# Generated on Tue Jul 15 08:40:58 AM CEST 2025

## Python Package Licenses
```
2025-07-15 08:40:59.226 | WARNING  | licensecheck.packageinfo:resolve_requirements:59 - ('/bin/sh: 1: uv: not found\n', '')
Traceback (most recent call last):
  File "/home/quantium/.local/share/pipx/venvs/licensecheck/lib/python3.12/site-packages/licensecheck/packageinfo.py", line 49, in resolve_requirements
    self.reqs = res_uv.get_reqs(
                ^^^^^^^^^^^^^^^^
  File "/home/quantium/.local/share/pipx/venvs/licensecheck/lib/python3.12/site-packages/licensecheck/resolvers/uv.py", line 43, in get_reqs
    raise RuntimeError(result.stderr, result.stdout)
RuntimeError: ('/bin/sh: 1: uv: not found\n', '')

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/quantium/.local/share/pipx/venvs/licensecheck/lib/python3.12/site-packages/packaging/requirements.py", line 36, in __init__
    parsed = _parse_requirement(requirement_string)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/quantium/.local/share/pipx/venvs/licensecheck/lib/python3.12/site-packages/packaging/_parser.py", line 62, in parse_requirement
    return _parse_requirement(Tokenizer(source, rules=DEFAULT_RULES))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/quantium/.local/share/pipx/venvs/licensecheck/lib/python3.12/site-packages/packaging/_parser.py", line 80, in _parse_requirement
    url, specifier, marker = _parse_requirement_details(tokenizer)
                             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/quantium/.local/share/pipx/venvs/licensecheck/lib/python3.12/site-packages/packaging/_parser.py", line 124, in _parse_requirement_details
    marker = _parse_requirement_marker(
             ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/quantium/.local/share/pipx/venvs/licensecheck/lib/python3.12/site-packages/packaging/_parser.py", line 145, in _parse_requirement_marker
    tokenizer.raise_syntax_error(
  File "/home/quantium/.local/share/pipx/venvs/licensecheck/lib/python3.12/site-packages/packaging/_tokenizer.py", line 168, in raise_syntax_error
    raise ParserSyntaxError(
packaging._tokenizer.ParserSyntaxError: Expected end or semicolon (after version specifier)
    jmespath==1.0.0               # boto3 dependency, pinned explicitly
            ~~~~~~~~~~~~~~~~~~~~~~^

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/home/quantium/.local/bin/licensecheck", line 8, in <module>
    sys.exit(cli())
             ^^^^^
  File "/home/quantium/.local/share/pipx/venvs/licensecheck/lib/python3.12/site-packages/licensecheck/cli.py", line 117, in cli
    ec = main(args)
         ^^^^^^^^^^
  File "/home/quantium/.local/share/pipx/venvs/licensecheck/lib/python3.12/site-packages/licensecheck/cli.py", line 165, in main
    incompatible, depsWithLicenses = checker.check(
                                     ^^^^^^^^^^^^^^
  File "/home/quantium/.local/share/pipx/venvs/licensecheck/lib/python3.12/site-packages/licensecheck/checker.py", line 33, in check
    package_info_manager.resolve_requirements(
  File "/home/quantium/.local/share/pipx/venvs/licensecheck/lib/python3.12/site-packages/licensecheck/packageinfo.py", line 65, in resolve_requirements
    self.reqs = res_native.get_reqs(
                ^^^^^^^^^^^^^^^^^^^^
  File "/home/quantium/.local/share/pipx/venvs/licensecheck/lib/python3.12/site-packages/licensecheck/resolvers/native.py", line 37, in get_reqs
    return do_get_reqs(
           ^^^^^^^^^^^^
  File "/home/quantium/.local/share/pipx/venvs/licensecheck/lib/python3.12/site-packages/licensecheck/resolvers/native.py", line 130, in do_get_reqs
    reqs.add(resolveReq(line))
             ^^^^^^^^^^^^^^^^
  File "/home/quantium/.local/share/pipx/venvs/licensecheck/lib/python3.12/site-packages/licensecheck/resolvers/native.py", line 72, in resolveReq
    requirement = Requirement(req)
                  ^^^^^^^^^^^^^^^^
  File "/home/quantium/.local/share/pipx/venvs/licensecheck/lib/python3.12/site-packages/packaging/requirements.py", line 38, in __init__
    raise InvalidRequirement(str(e)) from e
packaging.requirements.InvalidRequirement: Expected end or semicolon (after version specifier)
    jmespath==1.0.0               # boto3 dependency, pinned explicitly
            ~~~~~~~~~~~~~~~~~~~~~~^
```

## Project License Files
### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/lib/python3.12/site-packages/pip-24.0.dist-info/LICENSE.txt
```
Copyright (c) 2008-present The pip developers (see AUTHORS.txt file)

Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
the following conditions:

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/hf_xet-1.1.5.dist-info/licenses/LICENSE
```
                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/torch-2.3.0+cu121.dist-info/LICENSE
```
From PyTorch:

Copyright (c) 2016-     Facebook, Inc            (Adam Paszke)
Copyright (c) 2014-     Facebook, Inc            (Soumith Chintala)
Copyright (c) 2011-2014 Idiap Research Institute (Ronan Collobert)
Copyright (c) 2012-2014 Deepmind Technologies    (Koray Kavukcuoglu)
Copyright (c) 2011-2012 NEC Laboratories America (Koray Kavukcuoglu)
Copyright (c) 2011-2013 NYU                      (Clement Farabet)
Copyright (c) 2006-2010 NEC Laboratories America (Ronan Collobert, Leon Bottou, Iain Melvin, Jason Weston)
Copyright (c) 2006      Idiap Research Institute (Samy Bengio)
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/urllib3-2.5.0.dist-info/licenses/LICENSE.txt
```
MIT License

Copyright (c) 2008-2020 Andrey Petrov and contributors.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/h11-0.16.0.dist-info/licenses/LICENSE.txt
```
The MIT License (MIT)

Copyright (c) 2016 Nathaniel J. Smith <njs@pobox.com> and other contributors

Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/filelock-3.18.0.dist-info/licenses/LICENSE
```
This is free and unencumbered software released into the public domain.

Anyone is free to copy, modify, publish, use, compile, sell, or
distribute this software, either in source code form or as a compiled
binary, for any purpose, commercial or non-commercial, and by any
means.

In jurisdictions that recognize copyright laws, the author or authors
of this software dedicate any and all copyright interest in the
software to the public domain. We make this dedication for the benefit
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/scipy-1.16.0.dist-info/LICENSE.txt
```
Copyright (c) 2001-2002 Enthought, Inc. 2003, SciPy Developers.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions
are met:

1. Redistributions of source code must retain the above copyright
   notice, this list of conditions and the following disclaimer.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/cv2/LICENSE-3RD-PARTY.txt
```
OpenCV library is redistributed within opencv-python package.
This license applies to OpenCV binary in the directory cv2/.


                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/cv2/LICENSE.txt
```
MIT License

Copyright (c) Olli-Pekka Heinisuo

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/PyYAML-6.0.2.dist-info/LICENSE
```
Copyright (c) 2017-2021 Ingy döt Net
Copyright (c) 2006-2016 Kirill Simonov

Permission is hereby granted, free of charge, to any person obtaining a copy of
this software and associated documentation files (the "Software"), to deal in
the Software without restriction, including without limitation the rights to
use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies
of the Software, and to permit persons to whom the Software is furnished to do
so, subject to the following conditions:

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/timm-1.0.16.dist-info/licenses/LICENSE
```
                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/sympy/parsing/latex/LICENSE.txt
```
The MIT License (MIT)

Copyright 2016, latex2sympy

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/pip-25.1.1.dist-info/licenses/LICENSE.txt
```
Copyright (c) 2008-present The pip developers (see AUTHORS.txt file)

Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
the following conditions:

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/botocore-1.39.3.dist-info/LICENSE.txt
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/fsspec-2025.5.1.dist-info/licenses/LICENSE
```
BSD 3-Clause License

Copyright (c) 2018, Martin Durant
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/typing_inspection-0.4.1.dist-info/licenses/LICENSE
```
MIT License

Copyright (c) Pydantic Services Inc. 2025 to present

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/numpy-1.26.4.dist-info/LICENSE.txt
```
Copyright (c) 2005-2023, NumPy Developers.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

    * Redistributions of source code must retain the above copyright
       notice, this list of conditions and the following disclaimer.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/sympy-1.14.0.dist-info/licenses/LICENSE
```
Copyright (c) 2006-2023 SymPy Development Team

All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

  a. Redistributions of source code must retain the above copyright notice,
     this list of conditions and the following disclaimer.
  b. Redistributions in binary form must reproduce the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/pytest-8.4.1.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2004 Holger Krekel and others

Permission is hereby granted, free of charge, to any person obtaining a copy of
this software and associated documentation files (the "Software"), to deal in
the Software without restriction, including without limitation the rights to
use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies
of the Software, and to permit persons to whom the Software is furnished to do
so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/qdrant_client-1.14.3.dist-info/LICENSE
```
                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/httpcore-1.0.9.dist-info/licenses/LICENSE.md
```
Copyright © 2020, [Encode OSS Ltd](https://www.encode.io/).
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.

* Redistributions in binary form must reproduce the above copyright notice,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/mdurl-0.1.2.dist-info/LICENSE
```
Copyright (c) 2015 Vitaly Puzrin, Alex Kocharin.
Copyright (c) 2021 Taneli Hukkinen

Permission is hereby granted, free of charge, to any person
obtaining a copy of this software and associated documentation
files (the "Software"), to deal in the Software without
restriction, including without limitation the rights to use,
copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the
Software is furnished to do so, subject to the following
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/requests-2.32.4.dist-info/licenses/LICENSE
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/protobuf-6.31.1.dist-info/LICENSE
```
Copyright 2008 Google Inc.  All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

    * Redistributions of source code must retain the above copyright
notice, this list of conditions and the following disclaimer.
    * Redistributions in binary form must reproduce the above
copyright notice, this list of conditions and the following disclaimer
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/huggingface_hub-0.33.2.dist-info/LICENSE
```
                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/pydantic_core-2.33.2.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2022 Samuel Colvin

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/mpmath-1.3.0.dist-info/LICENSE
```
Copyright (c) 2005-2021 Fredrik Johansson and mpmath contributors

All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

  a. Redistributions of source code must retain the above copyright notice,
     this list of conditions and the following disclaimer.
  b. Redistributions in binary form must reproduce the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/psycopg2_binary-2.9.10.dist-info/LICENSE
```
psycopg2 and the LGPL
---------------------

psycopg2 is free software: you can redistribute it and/or modify it
under the terms of the GNU Lesser General Public License as published
by the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

psycopg2 is distributed in the hope that it will be useful, but WITHOUT
ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/s3transfer-0.13.0.dist-info/LICENSE.txt
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/regex-2024.11.6.dist-info/LICENSE.txt
```
This work was derived from the 're' module of CPython 2.6 and CPython 3.1,
copyright (c) 1998-2001 by Secret Labs AB and licensed under CNRI's Python 1.6
license.

All additions and alterations are licensed under the Apache 2.0 License.


                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/packaging-25.0.dist-info/licenses/LICENSE.APACHE
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/packaging-25.0.dist-info/licenses/LICENSE.BSD
```
Copyright (c) Donald Stufft and individual contributors.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

    1. Redistributions of source code must retain the above copyright notice,
       this list of conditions and the following disclaimer.

    2. Redistributions in binary form must reproduce the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/packaging-25.0.dist-info/licenses/LICENSE
```
This software is made available under the terms of *either* of the licenses
found in LICENSE.APACHE or LICENSE.BSD. Contributions to this software is made
under the terms of *both* these licenses.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/anyio-4.9.0.dist-info/LICENSE
```
The MIT License (MIT)

Copyright (c) 2018 Alex Grönholm

Permission is hereby granted, free of charge, to any person obtaining a copy of
this software and associated documentation files (the "Software"), to deal in
the Software without restriction, including without limitation the rights to
use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of
the Software, and to permit persons to whom the Software is furnished to do so,
subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/typing_extensions-4.14.1.dist-info/licenses/LICENSE
```
A. HISTORY OF THE SOFTWARE
==========================

Python was created in the early 1990s by Guido van Rossum at Stichting
Mathematisch Centrum (CWI, see https://www.cwi.nl) in the Netherlands
as a successor of a language called ABC.  Guido remains Python's
principal author, although it includes many contributions from others.

In 1995, Guido continued his work on Python at the Corporation for
National Research Initiatives (CNRI, see https://www.cnri.reston.va.us)
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/hpack-4.1.0.dist-info/LICENSE
```
The MIT License (MIT)

Copyright (c) 2014 Cory Benfield

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/opencv_python_headless-4.11.0.86.dist-info/LICENSE-3RD-PARTY.txt
```
OpenCV library is redistributed within opencv-python package.
This license applies to OpenCV binary in the directory cv2/.


                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/opencv_python_headless-4.11.0.86.dist-info/LICENSE.txt
```
MIT License

Copyright (c) Olli-Pekka Heinisuo

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/threadpoolctl-3.6.0.dist-info/licenses/LICENSE
```
Copyright (c) 2019, threadpoolctl contributors

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

    * Redistributions of source code must retain the above copyright notice,
      this list of conditions and the following disclaimer.
    * Redistributions in binary form must reproduce the above copyright
      notice, this list of conditions and the following disclaimer in the
      documentation and/or other materials provided with the distribution.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/pygments-2.19.2.dist-info/licenses/LICENSE
```
Copyright (c) 2006-2022 by the respective authors (see AUTHORS file).
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

* Redistributions of source code must retain the above copyright
  notice, this list of conditions and the following disclaimer.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/einops-0.8.1.dist-info/licenses/LICENSE
```
MIT License

Copyright (c) 2018 Alex Rogozhnikov

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/networkx-3.5.dist-info/licenses/LICENSE.txt
```
NetworkX is distributed with the 3-clause BSD license.

::

   Copyright (c) 2004-2025, NetworkX Developers
   Aric Hagberg <hagberg@lanl.gov>
   Dan Schult <dschult@colgate.edu>
   Pieter Swart <swart@lanl.gov>
   All rights reserved.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/hyperframe-6.1.0.dist-info/LICENSE
```
The MIT License (MIT)

Copyright (c) 2014 Cory Benfield

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/httpx-0.28.1.dist-info/licenses/LICENSE.md
```
Copyright © 2019, [Encode OSS Ltd](https://www.encode.io/).
All rights reserved.

Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.

* Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.

* Neither the name of the copyright holder nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/transformers-4.50.0.dist-info/LICENSE
```
Copyright 2018- The Hugging Face team. All rights reserved.

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/pytest_mock-3.14.1.dist-info/licenses/LICENSE
```
MIT License

Copyright (c) [2016] [Bruno Oliveira]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/rich-13.9.4.dist-info/LICENSE
```
Copyright (c) 2020 Will McGugan

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/pynvml-11.5.0.dist-info/LICENSE.txt
```
Copyright (c) 2011-2021, NVIDIA Corporation.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.

* Redistributions in binary form must reproduce the above copyright notice,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/psutil-5.9.8.dist-info/LICENSE
```
BSD 3-Clause License

Copyright (c) 2009, Jay Loden, Dave Daeschler, Giampaolo Rodola
All rights reserved.

Redistribution and use in source and binary forms, with or without modification,
are permitted provided that the following conditions are met:

 * Redistributions of source code must retain the above copyright notice, this
   list of conditions and the following disclaimer.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/sentence_transformers-3.3.1.dist-info/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/boto3-1.39.3.dist-info/LICENSE
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/h2-4.2.0.dist-info/LICENSE
```
The MIT License (MIT)

Copyright (c) 2015-2020 Cory Benfield and contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/certifi-2025.6.15.dist-info/licenses/LICENSE
```
This package contains a modified version of ca-bundle.crt:

ca-bundle.crt -- Bundle of CA Root Certificates

This is a bundle of X.509 certificates of public Certificate Authorities
(CA). These were automatically extracted from Mozilla's root certificates
file (certdata.txt).  This file can be found in the mozilla source tree:
https://hg.mozilla.org/mozilla-central/file/tip/security/nss/lib/ckfw/builtins/certdata.txt
It contains the certificates in PEM format and therefore
can be directly used with curl / libcurl / php_curl, or with
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/markdown_it_py-3.0.0.dist-info/LICENSE.markdown-it
```
Copyright (c) 2014 Vitaly Puzrin, Alex Kocharin.

Permission is hereby granted, free of charge, to any person
obtaining a copy of this software and associated documentation
files (the "Software"), to deal in the Software without
restriction, including without limitation the rights to use,
copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the
Software is furnished to do so, subject to the following
conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/markdown_it_py-3.0.0.dist-info/LICENSE
```
MIT License

Copyright (c) 2020 ExecutableBookProject

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/MarkupSafe-3.0.2.dist-info/LICENSE.txt
```
Copyright 2010 Pallets

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

1.  Redistributions of source code must retain the above copyright
    notice, this list of conditions and the following disclaimer.

2.  Redistributions in binary form must reproduce the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/grpcio-1.73.1.dist-info/LICENSE
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/scipy/_lib/_uarray/LICENSE
```
BSD 3-Clause License

Copyright (c) 2018, Quansight-Labs
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/scipy/fft/_pocketfft/LICENSE.md
```
Copyright (C) 2010-2019 Max-Planck-Society
All rights reserved.

Redistribution and use in source and binary forms, with or without modification,
are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.
* Redistributions in binary form must reproduce the above copyright notice, this
  list of conditions and the following disclaimer in the documentation and/or
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/scipy/sparse/linalg/_eigen/arpack/COPYING
```

BSD Software License

Pertains to ARPACK and P_ARPACK

Copyright (c) 1996-2008 Rice University.
Developed by D.C. Sorensen, R.B. Lehoucq, C. Yang, and K. Maschhoff.
All rights reserved.

Arpack has been renamed to arpack-ng.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/idna-3.10.dist-info/LICENSE.md
```
BSD 3-Clause License

Copyright (c) 2013-2024, Kim Davies and contributors.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

1. Redistributions of source code must retain the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/jinja2-3.1.6.dist-info/licenses/LICENSE.txt
```
Copyright 2007 Pallets

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

1.  Redistributions of source code must retain the above copyright
    notice, this list of conditions and the following disclaimer.

2.  Redistributions in binary form must reproduce the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/charset_normalizer-3.4.2.dist-info/licenses/LICENSE
```
MIT License

Copyright (c) 2025 TAHRI Ahmed R.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/pillow-11.3.0.dist-info/licenses/LICENSE
```
The Python Imaging Library (PIL) is

    Copyright © 1997-2011 by Secret Labs AB
    Copyright © 1995-2011 by Fredrik Lundh and contributors

Pillow is the friendly PIL fork. It is

    Copyright © 2010 by Jeffrey A. Clark and contributors

Like PIL, Pillow is licensed under the open source MIT-CMU License:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/click-8.2.1.dist-info/licenses/LICENSE.txt
```
Copyright 2014 Pallets

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

1.  Redistributions of source code must retain the above copyright
    notice, this list of conditions and the following disclaimer.

2.  Redistributions in binary form must reproduce the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/joblib-1.5.1.dist-info/licenses/LICENSE.txt
```
BSD 3-Clause License

Copyright (c) 2008-2021, The joblib developers.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/numpy/core/include/numpy/random/LICENSE.txt
```
  zlib License
  ------------

  Copyright (C) 2010 - 2019 ridiculous_fish, <libdivide@ridiculousfish.com>
  Copyright (C) 2016 - 2019 Kim Walisch, <kim.walisch@gmail.com>

  This software is provided 'as-is', without any express or implied
  warranty.  In no event will the authors be held liable for any damages
  arising from the use of this software.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/numpy/ma/LICENSE
```
* Copyright (c) 2006, University of Georgia and Pierre G.F. Gerard-Marchant
* All rights reserved.
* Redistribution and use in source and binary forms, with or without
* modification, are permitted provided that the following conditions are met:
*
*     * Redistributions of source code must retain the above copyright
*       notice, this list of conditions and the following disclaimer.
*     * Redistributions in binary form must reproduce the above copyright
*       notice, this list of conditions and the following disclaimer in the
*       documentation and/or other materials provided with the distribution.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/numpy/random/LICENSE.md
```
**This software is dual-licensed under the The University of Illinois/NCSA
Open Source License (NCSA) and The 3-Clause BSD License**

# NCSA Open Source License
**Copyright (c) 2019 Kevin Sheppard. All rights reserved.**

Developed by: Kevin Sheppard (<kevin.sheppard@economics.ox.ac.uk>,
<kevin.k.sheppard@gmail.com>)
[http://www.kevinsheppard.com](http://www.kevinsheppard.com)

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/sniffio-1.3.1.dist-info/LICENSE.MIT
```
The MIT License (MIT)

Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
the following conditions:

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/sniffio-1.3.1.dist-info/LICENSE
```
This software is made available under the terms of *either* of the
licenses found in LICENSE.APACHE2 or LICENSE.MIT. Contributions to are
made under the terms of *both* these licenses.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/sniffio-1.3.1.dist-info/LICENSE.APACHE2
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/annotated_types-0.7.0.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2022 the contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/portalocker-2.10.1.dist-info/LICENSE
```
Copyright 2022 Rick van Hattem

Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.

2. Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.

3. Neither the name of the copyright holder nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/python_dotenv-1.1.1.dist-info/licenses/LICENSE
```
Copyright (c) 2014, Saurabh Kumar (python-dotenv), 2013, Ted Tieken (django-dotenv-rw), 2013, Jacob Kaplan-Moss (django-dotenv)

Redistribution and use in source and binary forms, with or without modification,
are permitted provided that the following conditions are met:

- Redistributions of source code must retain the above copyright notice,
  this list of conditions and the following disclaimer.

- Redistributions in binary form must reproduce the above copyright notice,
  this list of conditions and the following disclaimer in the documentation
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/pluggy-1.6.0.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2015 holger krekel (rather uses bitbucket/hpk42)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/six-1.17.0.dist-info/LICENSE
```
Copyright (c) 2010-2024 Benjamin Peterson

Permission is hereby granted, free of charge, to any person obtaining a copy of
this software and associated documentation files (the "Software"), to deal in
the Software without restriction, including without limitation the rights to
use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of
the Software, and to permit persons to whom the Software is furnished to do so,
subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/torchvision-0.18.0+cu121.dist-info/LICENSE
```
BSD 3-Clause License

Copyright (c) Soumith Chintala 2016, 
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/scikit_learn-1.7.0.dist-info/COPYING
```
BSD 3-Clause License

Copyright (c) 2007-2024 The scikit-learn developers.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/sklearn/svm/src/liblinear/COPYRIGHT
```

Copyright (c) 2007-2014 The LIBLINEAR Project.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions
are met:

1. Redistributions of source code must retain the above copyright
notice, this list of conditions and the following disclaimer.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/sklearn/externals/array_api_compat/LICENSE
```
MIT License

Copyright (c) 2022 Consortium for Python Data API Standards

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/sklearn/externals/array_api_extra/LICENSE
```
MIT License

Copyright (c) 2024 Consortium for Python Data API Standards

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/jmespath-1.0.0.dist-info/LICENSE.txt
```
Copyright (c) 2013 Amazon.com, Inc. or its affiliates.  All Rights Reserved

Permission is hereby granted, free of charge, to any person obtaining a
copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish, dis-
tribute, sublicense, and/or sell copies of the Software, and to permit
persons to whom the Software is furnished to do so, subject to the fol-
lowing conditions:

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/pydantic-2.11.7.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2017 to present Pydantic Services Inc. and individual contributors.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/iniconfig-2.1.0.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2010 - 2023 Holger Krekel and others

Permission is hereby granted, free of charge, to any person obtaining a copy of
this software and associated documentation files (the "Software"), to deal in
the Software without restriction, including without limitation the rights to
use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies
of the Software, and to permit persons to whom the Software is furnished to do
so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/qdrant/extraction-legacy/.venv/lib/python3.12/site-packages/python_dateutil-2.9.0.post0.dist-info/LICENSE
```
Copyright 2017- Paul Ganssle <paul@ganssle.io>
Copyright 2017- dateutil contributors (see AUTHORS file)

   Licensed under the Apache License, Version 2.0 (the "License");
   you may not use this file except in compliance with the License.
   You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/hf_xet-1.1.5.dist-info/licenses/LICENSE
```
                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/torch-2.3.0+cu121.dist-info/LICENSE
```
From PyTorch:

Copyright (c) 2016-     Facebook, Inc            (Adam Paszke)
Copyright (c) 2014-     Facebook, Inc            (Soumith Chintala)
Copyright (c) 2011-2014 Idiap Research Institute (Ronan Collobert)
Copyright (c) 2012-2014 Deepmind Technologies    (Koray Kavukcuoglu)
Copyright (c) 2011-2012 NEC Laboratories America (Koray Kavukcuoglu)
Copyright (c) 2011-2013 NYU                      (Clement Farabet)
Copyright (c) 2006-2010 NEC Laboratories America (Ronan Collobert, Leon Bottou, Iain Melvin, Jason Weston)
Copyright (c) 2006      Idiap Research Institute (Samy Bengio)
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/urllib3-2.5.0.dist-info/licenses/LICENSE.txt
```
MIT License

Copyright (c) 2008-2020 Andrey Petrov and contributors.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/h11-0.16.0.dist-info/licenses/LICENSE.txt
```
The MIT License (MIT)

Copyright (c) 2016 Nathaniel J. Smith <njs@pobox.com> and other contributors

Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/filelock-3.18.0.dist-info/licenses/LICENSE
```
This is free and unencumbered software released into the public domain.

Anyone is free to copy, modify, publish, use, compile, sell, or
distribute this software, either in source code form or as a compiled
binary, for any purpose, commercial or non-commercial, and by any
means.

In jurisdictions that recognize copyright laws, the author or authors
of this software dedicate any and all copyright interest in the
software to the public domain. We make this dedication for the benefit
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/scipy-1.16.0.dist-info/LICENSE.txt
```
Copyright (c) 2001-2002 Enthought, Inc. 2003, SciPy Developers.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions
are met:

1. Redistributions of source code must retain the above copyright
   notice, this list of conditions and the following disclaimer.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/cv2/LICENSE-3RD-PARTY.txt
```
OpenCV library is redistributed within opencv-python package.
This license applies to OpenCV binary in the directory cv2/.


                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/cv2/LICENSE.txt
```
MIT License

Copyright (c) Olli-Pekka Heinisuo

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/PyYAML-6.0.2.dist-info/LICENSE
```
Copyright (c) 2017-2021 Ingy döt Net
Copyright (c) 2006-2016 Kirill Simonov

Permission is hereby granted, free of charge, to any person obtaining a copy of
this software and associated documentation files (the "Software"), to deal in
the Software without restriction, including without limitation the rights to
use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies
of the Software, and to permit persons to whom the Software is furnished to do
so, subject to the following conditions:

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/sympy/parsing/latex/LICENSE.txt
```
The MIT License (MIT)

Copyright 2016, latex2sympy

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/pip-25.1.1.dist-info/licenses/LICENSE.txt
```
Copyright (c) 2008-present The pip developers (see AUTHORS.txt file)

Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
the following conditions:

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/timm-1.0.17.dist-info/licenses/LICENSE
```
                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/fsspec-2025.5.1.dist-info/licenses/LICENSE
```
BSD 3-Clause License

Copyright (c) 2018, Martin Durant
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/typing_inspection-0.4.1.dist-info/licenses/LICENSE
```
MIT License

Copyright (c) Pydantic Services Inc. 2025 to present

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/numpy-1.26.4.dist-info/LICENSE.txt
```
Copyright (c) 2005-2023, NumPy Developers.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

    * Redistributions of source code must retain the above copyright
       notice, this list of conditions and the following disclaimer.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/sympy-1.14.0.dist-info/licenses/LICENSE
```
Copyright (c) 2006-2023 SymPy Development Team

All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

  a. Redistributions of source code must retain the above copyright notice,
     this list of conditions and the following disclaimer.
  b. Redistributions in binary form must reproduce the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/qdrant_client-1.14.3.dist-info/LICENSE
```
                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/httpcore-1.0.9.dist-info/licenses/LICENSE.md
```
Copyright © 2020, [Encode OSS Ltd](https://www.encode.io/).
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.

* Redistributions in binary form must reproduce the above copyright notice,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/mdurl-0.1.2.dist-info/LICENSE
```
Copyright (c) 2015 Vitaly Puzrin, Alex Kocharin.
Copyright (c) 2021 Taneli Hukkinen

Permission is hereby granted, free of charge, to any person
obtaining a copy of this software and associated documentation
files (the "Software"), to deal in the Software without
restriction, including without limitation the rights to use,
copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the
Software is furnished to do so, subject to the following
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/requests-2.32.4.dist-info/licenses/LICENSE
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/protobuf-6.31.1.dist-info/LICENSE
```
Copyright 2008 Google Inc.  All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

    * Redistributions of source code must retain the above copyright
notice, this list of conditions and the following disclaimer.
    * Redistributions in binary form must reproduce the above
copyright notice, this list of conditions and the following disclaimer
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/pydantic_core-2.33.2.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2022 Samuel Colvin

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/mpmath-1.3.0.dist-info/LICENSE
```
Copyright (c) 2005-2021 Fredrik Johansson and mpmath contributors

All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

  a. Redistributions of source code must retain the above copyright notice,
     this list of conditions and the following disclaimer.
  b. Redistributions in binary form must reproduce the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/psycopg2_binary-2.9.10.dist-info/LICENSE
```
psycopg2 and the LGPL
---------------------

psycopg2 is free software: you can redistribute it and/or modify it
under the terms of the GNU Lesser General Public License as published
by the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

psycopg2 is distributed in the hope that it will be useful, but WITHOUT
ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/s3transfer-0.13.0.dist-info/LICENSE.txt
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/regex-2024.11.6.dist-info/LICENSE.txt
```
This work was derived from the 're' module of CPython 2.6 and CPython 3.1,
copyright (c) 1998-2001 by Secret Labs AB and licensed under CNRI's Python 1.6
license.

All additions and alterations are licensed under the Apache 2.0 License.


                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/packaging-25.0.dist-info/licenses/LICENSE.APACHE
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/packaging-25.0.dist-info/licenses/LICENSE.BSD
```
Copyright (c) Donald Stufft and individual contributors.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

    1. Redistributions of source code must retain the above copyright notice,
       this list of conditions and the following disclaimer.

    2. Redistributions in binary form must reproduce the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/packaging-25.0.dist-info/licenses/LICENSE
```
This software is made available under the terms of *either* of the licenses
found in LICENSE.APACHE or LICENSE.BSD. Contributions to this software is made
under the terms of *both* these licenses.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/anyio-4.9.0.dist-info/LICENSE
```
The MIT License (MIT)

Copyright (c) 2018 Alex Grönholm

Permission is hereby granted, free of charge, to any person obtaining a copy of
this software and associated documentation files (the "Software"), to deal in
the Software without restriction, including without limitation the rights to
use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of
the Software, and to permit persons to whom the Software is furnished to do so,
subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/typing_extensions-4.14.1.dist-info/licenses/LICENSE
```
A. HISTORY OF THE SOFTWARE
==========================

Python was created in the early 1990s by Guido van Rossum at Stichting
Mathematisch Centrum (CWI, see https://www.cwi.nl) in the Netherlands
as a successor of a language called ABC.  Guido remains Python's
principal author, although it includes many contributions from others.

In 1995, Guido continued his work on Python at the Corporation for
National Research Initiatives (CNRI, see https://www.cnri.reston.va.us)
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/hpack-4.1.0.dist-info/LICENSE
```
The MIT License (MIT)

Copyright (c) 2014 Cory Benfield

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/opencv_python_headless-4.11.0.86.dist-info/LICENSE-3RD-PARTY.txt
```
OpenCV library is redistributed within opencv-python package.
This license applies to OpenCV binary in the directory cv2/.


                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/opencv_python_headless-4.11.0.86.dist-info/LICENSE.txt
```
MIT License

Copyright (c) Olli-Pekka Heinisuo

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/threadpoolctl-3.6.0.dist-info/licenses/LICENSE
```
Copyright (c) 2019, threadpoolctl contributors

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

    * Redistributions of source code must retain the above copyright notice,
      this list of conditions and the following disclaimer.
    * Redistributions in binary form must reproduce the above copyright
      notice, this list of conditions and the following disclaimer in the
      documentation and/or other materials provided with the distribution.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/pygments-2.19.2.dist-info/licenses/LICENSE
```
Copyright (c) 2006-2022 by the respective authors (see AUTHORS file).
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

* Redistributions of source code must retain the above copyright
  notice, this list of conditions and the following disclaimer.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/einops-0.8.1.dist-info/licenses/LICENSE
```
MIT License

Copyright (c) 2018 Alex Rogozhnikov

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/botocore-1.39.4.dist-info/LICENSE.txt
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/networkx-3.5.dist-info/licenses/LICENSE.txt
```
NetworkX is distributed with the 3-clause BSD license.

::

   Copyright (c) 2004-2025, NetworkX Developers
   Aric Hagberg <hagberg@lanl.gov>
   Dan Schult <dschult@colgate.edu>
   Pieter Swart <swart@lanl.gov>
   All rights reserved.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/hyperframe-6.1.0.dist-info/LICENSE
```
The MIT License (MIT)

Copyright (c) 2014 Cory Benfield

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/httpx-0.28.1.dist-info/licenses/LICENSE.md
```
Copyright © 2019, [Encode OSS Ltd](https://www.encode.io/).
All rights reserved.

Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.

* Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.

* Neither the name of the copyright holder nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/transformers-4.50.0.dist-info/LICENSE
```
Copyright 2018- The Hugging Face team. All rights reserved.

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/rich-13.9.4.dist-info/LICENSE
```
Copyright (c) 2020 Will McGugan

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/pynvml-11.5.0.dist-info/LICENSE.txt
```
Copyright (c) 2011-2021, NVIDIA Corporation.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.

* Redistributions in binary form must reproduce the above copyright notice,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/psutil-5.9.8.dist-info/LICENSE
```
BSD 3-Clause License

Copyright (c) 2009, Jay Loden, Dave Daeschler, Giampaolo Rodola
All rights reserved.

Redistribution and use in source and binary forms, with or without modification,
are permitted provided that the following conditions are met:

 * Redistributions of source code must retain the above copyright notice, this
   list of conditions and the following disclaimer.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/sentence_transformers-3.3.1.dist-info/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/h2-4.2.0.dist-info/LICENSE
```
The MIT License (MIT)

Copyright (c) 2015-2020 Cory Benfield and contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/certifi-2025.7.14.dist-info/licenses/LICENSE
```
This package contains a modified version of ca-bundle.crt:

ca-bundle.crt -- Bundle of CA Root Certificates

This is a bundle of X.509 certificates of public Certificate Authorities
(CA). These were automatically extracted from Mozilla's root certificates
file (certdata.txt).  This file can be found in the mozilla source tree:
https://hg.mozilla.org/mozilla-central/file/tip/security/nss/lib/ckfw/builtins/certdata.txt
It contains the certificates in PEM format and therefore
can be directly used with curl / libcurl / php_curl, or with
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/markdown_it_py-3.0.0.dist-info/LICENSE.markdown-it
```
Copyright (c) 2014 Vitaly Puzrin, Alex Kocharin.

Permission is hereby granted, free of charge, to any person
obtaining a copy of this software and associated documentation
files (the "Software"), to deal in the Software without
restriction, including without limitation the rights to use,
copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the
Software is furnished to do so, subject to the following
conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/markdown_it_py-3.0.0.dist-info/LICENSE
```
MIT License

Copyright (c) 2020 ExecutableBookProject

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/MarkupSafe-3.0.2.dist-info/LICENSE.txt
```
Copyright 2010 Pallets

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

1.  Redistributions of source code must retain the above copyright
    notice, this list of conditions and the following disclaimer.

2.  Redistributions in binary form must reproduce the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/grpcio-1.73.1.dist-info/LICENSE
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/scipy/_lib/_uarray/LICENSE
```
BSD 3-Clause License

Copyright (c) 2018, Quansight-Labs
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/scipy/fft/_pocketfft/LICENSE.md
```
Copyright (C) 2010-2019 Max-Planck-Society
All rights reserved.

Redistribution and use in source and binary forms, with or without modification,
are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.
* Redistributions in binary form must reproduce the above copyright notice, this
  list of conditions and the following disclaimer in the documentation and/or
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/scipy/sparse/linalg/_eigen/arpack/COPYING
```

BSD Software License

Pertains to ARPACK and P_ARPACK

Copyright (c) 1996-2008 Rice University.
Developed by D.C. Sorensen, R.B. Lehoucq, C. Yang, and K. Maschhoff.
All rights reserved.

Arpack has been renamed to arpack-ng.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/idna-3.10.dist-info/LICENSE.md
```
BSD 3-Clause License

Copyright (c) 2013-2024, Kim Davies and contributors.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

1. Redistributions of source code must retain the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/jinja2-3.1.6.dist-info/licenses/LICENSE.txt
```
Copyright 2007 Pallets

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

1.  Redistributions of source code must retain the above copyright
    notice, this list of conditions and the following disclaimer.

2.  Redistributions in binary form must reproduce the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/charset_normalizer-3.4.2.dist-info/licenses/LICENSE
```
MIT License

Copyright (c) 2025 TAHRI Ahmed R.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/pillow-11.3.0.dist-info/licenses/LICENSE
```
The Python Imaging Library (PIL) is

    Copyright © 1997-2011 by Secret Labs AB
    Copyright © 1995-2011 by Fredrik Lundh and contributors

Pillow is the friendly PIL fork. It is

    Copyright © 2010 by Jeffrey A. Clark and contributors

Like PIL, Pillow is licensed under the open source MIT-CMU License:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/click-8.2.1.dist-info/licenses/LICENSE.txt
```
Copyright 2014 Pallets

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

1.  Redistributions of source code must retain the above copyright
    notice, this list of conditions and the following disclaimer.

2.  Redistributions in binary form must reproduce the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/joblib-1.5.1.dist-info/licenses/LICENSE.txt
```
BSD 3-Clause License

Copyright (c) 2008-2021, The joblib developers.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/numpy/core/include/numpy/random/LICENSE.txt
```
  zlib License
  ------------

  Copyright (C) 2010 - 2019 ridiculous_fish, <libdivide@ridiculousfish.com>
  Copyright (C) 2016 - 2019 Kim Walisch, <kim.walisch@gmail.com>

  This software is provided 'as-is', without any express or implied
  warranty.  In no event will the authors be held liable for any damages
  arising from the use of this software.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/numpy/ma/LICENSE
```
* Copyright (c) 2006, University of Georgia and Pierre G.F. Gerard-Marchant
* All rights reserved.
* Redistribution and use in source and binary forms, with or without
* modification, are permitted provided that the following conditions are met:
*
*     * Redistributions of source code must retain the above copyright
*       notice, this list of conditions and the following disclaimer.
*     * Redistributions in binary form must reproduce the above copyright
*       notice, this list of conditions and the following disclaimer in the
*       documentation and/or other materials provided with the distribution.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/numpy/random/LICENSE.md
```
**This software is dual-licensed under the The University of Illinois/NCSA
Open Source License (NCSA) and The 3-Clause BSD License**

# NCSA Open Source License
**Copyright (c) 2019 Kevin Sheppard. All rights reserved.**

Developed by: Kevin Sheppard (<kevin.sheppard@economics.ox.ac.uk>,
<kevin.k.sheppard@gmail.com>)
[http://www.kevinsheppard.com](http://www.kevinsheppard.com)

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/sniffio-1.3.1.dist-info/LICENSE.MIT
```
The MIT License (MIT)

Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
the following conditions:

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/sniffio-1.3.1.dist-info/LICENSE
```
This software is made available under the terms of *either* of the
licenses found in LICENSE.APACHE2 or LICENSE.MIT. Contributions to are
made under the terms of *both* these licenses.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/sniffio-1.3.1.dist-info/LICENSE.APACHE2
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/annotated_types-0.7.0.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2022 the contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/portalocker-2.10.1.dist-info/LICENSE
```
Copyright 2022 Rick van Hattem

Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.

2. Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.

3. Neither the name of the copyright holder nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/python_dotenv-1.1.1.dist-info/licenses/LICENSE
```
Copyright (c) 2014, Saurabh Kumar (python-dotenv), 2013, Ted Tieken (django-dotenv-rw), 2013, Jacob Kaplan-Moss (django-dotenv)

Redistribution and use in source and binary forms, with or without modification,
are permitted provided that the following conditions are met:

- Redistributions of source code must retain the above copyright notice,
  this list of conditions and the following disclaimer.

- Redistributions in binary form must reproduce the above copyright notice,
  this list of conditions and the following disclaimer in the documentation
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/six-1.17.0.dist-info/LICENSE
```
Copyright (c) 2010-2024 Benjamin Peterson

Permission is hereby granted, free of charge, to any person obtaining a copy of
this software and associated documentation files (the "Software"), to deal in
the Software without restriction, including without limitation the rights to
use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of
the Software, and to permit persons to whom the Software is furnished to do so,
subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/torchvision-0.18.0+cu121.dist-info/LICENSE
```
BSD 3-Clause License

Copyright (c) Soumith Chintala 2016, 
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/scikit_learn-1.7.0.dist-info/COPYING
```
BSD 3-Clause License

Copyright (c) 2007-2024 The scikit-learn developers.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/sklearn/svm/src/liblinear/COPYRIGHT
```

Copyright (c) 2007-2014 The LIBLINEAR Project.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions
are met:

1. Redistributions of source code must retain the above copyright
notice, this list of conditions and the following disclaimer.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/sklearn/externals/array_api_compat/LICENSE
```
MIT License

Copyright (c) 2022 Consortium for Python Data API Standards

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/sklearn/externals/array_api_extra/LICENSE
```
MIT License

Copyright (c) 2024 Consortium for Python Data API Standards

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/boto3-1.39.4.dist-info/LICENSE
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/jmespath-1.0.0.dist-info/LICENSE.txt
```
Copyright (c) 2013 Amazon.com, Inc. or its affiliates.  All Rights Reserved

Permission is hereby granted, free of charge, to any person obtaining a
copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish, dis-
tribute, sublicense, and/or sell copies of the Software, and to permit
persons to whom the Software is furnished to do so, subject to the fol-
lowing conditions:

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/pydantic-2.11.7.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2017 to present Pydantic Services Inc. and individual contributors.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/python_dateutil-2.9.0.post0.dist-info/LICENSE
```
Copyright 2017- Paul Ganssle <paul@ganssle.io>
Copyright 2017- dateutil contributors (see AUTHORS file)

   Licensed under the Apache License, Version 2.0 (the "License");
   you may not use this file except in compliance with the License.
   You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline/.venv/lib/python3.12/site-packages/huggingface_hub-0.33.4.dist-info/LICENSE
```
                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/split2/LICENSE
```
Copyright (c) 2014-2018, Matteo Collina <hello@matteocollina.com>

Permission to use, copy, modify, and/or distribute this software for any
purpose with or without fee is hereby granted, provided that the above
copyright notice and this permission notice appear in all copies.

THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES
WITH REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF
MERCHANTABILITY AND FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR
ANY SPECIAL, DIRECT, INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@cspotcode/source-map-support/LICENSE.md
```
The MIT License (MIT)

Copyright (c) 2014 Evan Wallace

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/pg-int8/LICENSE
```
Copyright © 2017, Charmander <~@charmander.me>

Permission to use, copy, modify, and/or distribute this software for any
purpose with or without fee is hereby granted, provided that the above
copyright notice and this permission notice appear in all copies.

THE SOFTWARE IS PROVIDED “AS IS” AND THE AUTHOR DISCLAIMS ALL WARRANTIES WITH
REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF MERCHANTABILITY AND
FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR ANY SPECIAL, DIRECT,
INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES WHATSOEVER RESULTING FROM
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-crypto/crc32c/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-crypto/sha256-js/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-crypto/sha1-browser/node_modules/@smithy/util-utf8/node_modules/@smithy/util-buffer-from/node_modules/@smithy/is-array-buffer/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-crypto/sha1-browser/node_modules/@smithy/util-utf8/node_modules/@smithy/util-buffer-from/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-crypto/sha1-browser/node_modules/@smithy/util-utf8/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-crypto/sha1-browser/LICENSE
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-crypto/supports-web-crypto/LICENSE
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-crypto/util/node_modules/@smithy/util-utf8/node_modules/@smithy/util-buffer-from/node_modules/@smithy/is-array-buffer/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-crypto/util/node_modules/@smithy/util-utf8/node_modules/@smithy/util-buffer-from/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-crypto/util/node_modules/@smithy/util-utf8/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-crypto/util/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-crypto/crc32/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-crypto/sha256-browser/node_modules/@smithy/util-utf8/node_modules/@smithy/util-buffer-from/node_modules/@smithy/is-array-buffer/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-crypto/sha256-browser/node_modules/@smithy/util-utf8/node_modules/@smithy/util-buffer-from/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-crypto/sha256-browser/node_modules/@smithy/util-utf8/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-crypto/sha256-browser/LICENSE
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/postgres-range/LICENSE
```
MIT License

Copyright (c) 2021 Abbas Mashayekh

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/typescript/LICENSE.txt
```
Apache License

Version 2.0, January 2004

http://www.apache.org/licenses/ 

TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

1. Definitions.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/fast-xml-parser/LICENSE
```
MIT License

Copyright (c) 2017 Amit Kumar Gupta

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/bowser/LICENSE
```
Copyright 2015, Dustin Diaz (the "Original Author")
All rights reserved.

MIT License

Permission is hereby granted, free of charge, to any person
obtaining a copy of this software and associated documentation
files (the "Software"), to deal in the Software without
restriction, including without limitation the rights to use,
copy, modify, merge, publish, distribute, sublicense, and/or sell
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/make-error/LICENSE
```
Copyright 2014 Julien Fontanet

Permission to use, copy, modify, and/or distribute this software for any purpose with or without fee is hereby granted, provided that the above copyright notice and this permission notice appear in all copies.

THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES WITH REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR ANY SPECIAL, DIRECT, INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS, WHETHER IN AN ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION, ARISING OUT OF OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THIS SOFTWARE.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/acorn/LICENSE
```
MIT License

Copyright (C) 2012-2022 by various contributors (see AUTHORS)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/pg-connection-string/LICENSE
```
The MIT License (MIT)

Copyright (c) 2014 Iced Development

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@jridgewell/sourcemap-codec/LICENSE
```
The MIT License

Copyright (c) 2015 Rich Harris

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@jridgewell/trace-mapping/LICENSE
```
Copyright 2022 Justin Ridgewell <justin@ridgewell.name>

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@jridgewell/resolve-uri/LICENSE
```
Copyright 2019 Justin Ridgewell <jridgewell@google.com>

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/obuf/LICENSE
```
Copyright Fedor Indutny, 2015.

Permission is hereby granted, free of charge, to any person obtaining a
copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to permit
persons to whom the Software is furnished to do so, subject to the
following conditions:

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/uuid/LICENSE.md
```
The MIT License (MIT)

Copyright (c) 2010-2020 Robert Kieffer and other contributors

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/pg-cloudflare/LICENSE
```
MIT License

Copyright (c) 2010 - 2021 Brian Carlson

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/v8-compile-cache-lib/LICENSE
```
The MIT License (MIT)

Copyright (c) 2019 Andres Suarez

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/util-middleware/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/md5-js/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/util-body-length-browser/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/hash-node/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/invalid-dependency/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/middleware-retry/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/node-http-handler/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/util-hex-encoding/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/core/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/util-defaults-mode-browser/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/eventstream-serde-browser/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/middleware-serde/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/credential-provider-imds/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/eventstream-serde-config-resolver/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/eventstream-serde-universal/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/middleware-endpoint/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/util-uri-escape/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/shared-ini-file-loader/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/util-body-length-node/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/chunked-blob-reader-native/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/signature-v4/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/util-retry/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/fetch-http-handler/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/eventstream-serde-node/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/abort-controller/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/hash-stream-node/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/url-parser/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/node-config-provider/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/util-base64/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/querystring-parser/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/util-waiter/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/util-config-provider/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/util-defaults-mode-node/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/middleware-content-length/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/types/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/util-utf8/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/middleware-stack/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/smithy-client/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/service-error-classification/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/protocol-http/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/eventstream-codec/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/is-array-buffer/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/util-buffer-from/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/util-stream/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/hash-blob-browser/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/chunked-blob-reader/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/config-resolver/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/util-endpoints/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/querystring-builder/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@smithy/property-provider/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@tsconfig/node14/LICENSE
```
MIT License

Copyright (c) Microsoft Corporation.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@tsconfig/node10/LICENSE
```
MIT License

Copyright (c) Microsoft Corporation.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@tsconfig/node16/LICENSE
```
MIT License

Copyright (c) Microsoft Corporation.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@tsconfig/node12/LICENSE
```
MIT License

Copyright (c) Microsoft Corporation.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/xtend/LICENSE
```
The MIT License (MIT)
Copyright (c) 2012-2014 Raynos.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/dotenv/LICENSE
```
Copyright (c) 2015, Scott Motte
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.

* Redistributions in binary form must reproduce the above copyright notice,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-sdk/credential-provider-process/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-sdk/middleware-user-agent/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-sdk/client-s3/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-sdk/middleware-expect-continue/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-sdk/util-arn-parser/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-sdk/middleware-flexible-checksums/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-sdk/util-locate-window/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-sdk/client-sso/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-sdk/xml-builder/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-sdk/util-user-agent-node/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-sdk/middleware-bucket-endpoint/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-sdk/signature-v4-multi-region/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-sdk/middleware-ssec/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-sdk/region-config-resolver/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-sdk/credential-provider-ini/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-sdk/util-user-agent-browser/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-sdk/middleware-host-header/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-sdk/middleware-recursion-detection/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-sdk/credential-provider-env/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-sdk/middleware-location-constraint/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-sdk/types/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-sdk/credential-provider-sso/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-sdk/middleware-logger/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-sdk/token-providers/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-sdk/credential-provider-web-identity/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-sdk/util-endpoints/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-sdk/middleware-sdk-s3/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@aws-sdk/credential-provider-node/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/create-require/LICENSE
```
MIT License

Copyright (c) 2020

Maël Nison <nison.mael@gmail.com>
Paul Soporan <paul.soporan@gmail.com>
Pooya Parsa <pyapar@gmail.com>

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/pg/LICENSE
```
MIT License

Copyright (c) 2010 - 2021 Brian Carlson

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/pg-numeric/LICENSE
```
Copyright 2019 Charmander <~@charmander.me>

Permission to use, copy, modify, and distribute this software for any
purpose with or without fee is hereby granted, provided that the above
copyright notice and this permission notice appear in all copies.

THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES
WITH REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF
MERCHANTABILITY AND FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR
ANY SPECIAL, DIRECT, INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/diff/LICENSE
```
Software License Agreement (BSD License)

Copyright (c) 2009-2015, Kevin Decker <kpdecker@gmail.com>

All rights reserved.

Redistribution and use of this software in source and binary forms, with or without modification,
are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/ts-node/LICENSE
```
The MIT License (MIT)

Copyright (c) 2014 Blake Embrey (hello@blakeembrey.com)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/acorn-walk/LICENSE
```
MIT License

Copyright (C) 2012-2020 by various contributors (see AUTHORS)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/tslib/LICENSE.txt
```
Copyright (c) Microsoft Corporation.

Permission to use, copy, modify, and/or distribute this software for any
purpose with or without fee is hereby granted.

THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES WITH
REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF MERCHANTABILITY
AND FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR ANY SPECIAL, DIRECT,
INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES WHATSOEVER RESULTING FROM
LOSS OF USE, DATA OR PROFITS, WHETHER IN AN ACTION OF CONTRACT, NEGLIGENCE OR
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/arg/LICENSE.md
```
MIT License

Copyright (c) 2017-2019 Zeit, Inc.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@types/pg/LICENSE
```
    MIT License

    Copyright (c) Microsoft Corporation.

    Permission is hereby granted, free of charge, to any person obtaining a copy
    of this software and associated documentation files (the "Software"), to deal
    in the Software without restriction, including without limitation the rights
    to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
    copies of the Software, and to permit persons to whom the Software is
    furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/@types/node/LICENSE
```
    MIT License

    Copyright (c) Microsoft Corporation.

    Permission is hereby granted, free of charge, to any person obtaining a copy
    of this software and associated documentation files (the "Software"), to deal
    in the Software without restriction, including without limitation the rights
    to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
    copies of the Software, and to permit persons to whom the Software is
    furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/strnum/LICENSE
```
MIT License

Copyright (c) 2021 Natural Intelligence

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/pg-protocol/LICENSE
```
MIT License

Copyright (c) 2010 - 2021 Brian Carlson

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/utilities/ts/node_modules/pg-pool/LICENSE
```
MIT License

Copyright (c) 2017 Brian M. Carlson

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/python_multipart-0.0.20.dist-info/licenses/LICENSE.txt
```
Copyright 2012, Andrew Dunham

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

   https://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/urllib3-2.5.0.dist-info/licenses/LICENSE.txt
```
MIT License

Copyright (c) 2008-2020 Andrey Petrov and contributors.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/h11-0.16.0.dist-info/licenses/LICENSE.txt
```
The MIT License (MIT)

Copyright (c) 2016 Nathaniel J. Smith <njs@pobox.com> and other contributors

Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/PyYAML-6.0.2.dist-info/LICENSE
```
Copyright (c) 2017-2021 Ingy döt Net
Copyright (c) 2006-2016 Kirill Simonov

Permission is hereby granted, free of charge, to any person obtaining a copy of
this software and associated documentation files (the "Software"), to deal in
the Software without restriction, including without limitation the rights to
use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies
of the Software, and to permit persons to whom the Software is furnished to do
so, subject to the following conditions:

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/asyncio_mqtt-0.16.2.dist-info/LICENSE
```
Copyright 2020 (c) SBT Instruments

Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.

2. Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.

3. Neither the name of the copyright holder nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/pip-25.1.1.dist-info/licenses/LICENSE.txt
```
Copyright (c) 2008-present The pip developers (see AUTHORS.txt file)

Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
the following conditions:

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/pyasn1-0.6.1.dist-info/LICENSE.rst
```
Copyright (c) 2005-2020, Ilya Etingof <etingof@gmail.com>
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

  * Redistributions of source code must retain the above copyright notice, 
    this list of conditions and the following disclaimer.

  * Redistributions in binary form must reproduce the above copyright notice,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/typing_inspection-0.4.1.dist-info/licenses/LICENSE
```
MIT License

Copyright (c) Pydantic Services Inc. 2025 to present

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/pytest-8.4.1.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2004 Holger Krekel and others

Permission is hereby granted, free of charge, to any person obtaining a copy of
this software and associated documentation files (the "Software"), to deal in
the Software without restriction, including without limitation the rights to
use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies
of the Software, and to permit persons to whom the Software is furnished to do
so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/httpcore-1.0.9.dist-info/licenses/LICENSE.md
```
Copyright © 2020, [Encode OSS Ltd](https://www.encode.io/).
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.

* Redistributions in binary form must reproduce the above copyright notice,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/mdurl-0.1.2.dist-info/LICENSE
```
Copyright (c) 2015 Vitaly Puzrin, Alex Kocharin.
Copyright (c) 2021 Taneli Hukkinen

Permission is hereby granted, free of charge, to any person
obtaining a copy of this software and associated documentation
files (the "Software"), to deal in the Software without
restriction, including without limitation the rights to use,
copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the
Software is furnished to do so, subject to the following
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/cffi-1.17.1.dist-info/LICENSE
```

Except when otherwise stated (look for LICENSE files in directories or
information at the beginning of each file) all software and
documentation is licensed as follows: 

    The MIT License

    Permission is hereby granted, free of charge, to any person 
    obtaining a copy of this software and associated documentation 
    files (the "Software"), to deal in the Software without 
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/uvloop-0.21.0.dist-info/LICENSE-APACHE
```
Copyright (C) 2016-present the uvloop authors and contributors.

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/uvloop-0.21.0.dist-info/LICENSE-MIT
```
The MIT License

Copyright (C) 2016-present the uvloop authors and contributors.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/requests-2.32.4.dist-info/licenses/LICENSE
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/pydantic_core-2.33.2.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2022 Samuel Colvin

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/fastapi-0.116.1.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2018 Sebastián Ramírez

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/passlib-1.7.4.dist-info/LICENSE
```
.. -*- restructuredtext -*-

=====================
Copyrights & Licenses
=====================

Credits
=======
Passlib is primarily developed by Eli Collins.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/packaging-25.0.dist-info/licenses/LICENSE.APACHE
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/packaging-25.0.dist-info/licenses/LICENSE.BSD
```
Copyright (c) Donald Stufft and individual contributors.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

    1. Redistributions of source code must retain the above copyright notice,
       this list of conditions and the following disclaimer.

    2. Redistributions in binary form must reproduce the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/packaging-25.0.dist-info/licenses/LICENSE
```
This software is made available under the terms of *either* of the licenses
found in LICENSE.APACHE or LICENSE.BSD. Contributions to this software is made
under the terms of *both* these licenses.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/anyio-4.9.0.dist-info/LICENSE
```
The MIT License (MIT)

Copyright (c) 2018 Alex Grönholm

Permission is hereby granted, free of charge, to any person obtaining a copy of
this software and associated documentation files (the "Software"), to deal in
the Software without restriction, including without limitation the rights to
use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of
the Software, and to permit persons to whom the Software is furnished to do so,
subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/typing_extensions-4.14.1.dist-info/licenses/LICENSE
```
A. HISTORY OF THE SOFTWARE
==========================

Python was created in the early 1990s by Guido van Rossum at Stichting
Mathematisch Centrum (CWI, see https://www.cwi.nl) in the Netherlands
as a successor of a language called ABC.  Guido remains Python's
principal author, although it includes many contributions from others.

In 1995, Guido continued his work on Python at the Corporation for
National Research Initiatives (CNRI, see https://www.cnri.reston.va.us)
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/structlog-23.3.0.dist-info/licenses/LICENSE-APACHE
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/structlog-23.3.0.dist-info/licenses/LICENSE-MIT
```
The MIT License (MIT)

Copyright (c) 2013 Hynek Schlawack and the structlog contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/pygments-2.19.2.dist-info/licenses/LICENSE
```
Copyright (c) 2006-2022 by the respective authors (see AUTHORS file).
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

* Redistributions of source code must retain the above copyright
  notice, this list of conditions and the following disclaimer.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/bcrypt-4.3.0.dist-info/LICENSE
```
                              Apache License
                        Version 2.0, January 2004
                     http://www.apache.org/licenses/

TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

1. Definitions.

   "License" shall mean the terms and conditions for use, reproduction,
   and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/aioredis-2.0.1.dist-info/LICENSE
```
The MIT License (MIT)

Copyright (c) 2014-2017 Alexey Popravka
Copyright (c) 2021 Sean Stewart

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/httpx-0.28.1.dist-info/licenses/LICENSE.md
```
Copyright © 2019, [Encode OSS Ltd](https://www.encode.io/).
All rights reserved.

Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.

* Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.

* Neither the name of the copyright holder nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/aiofiles-23.2.1.dist-info/licenses/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/python_jose-3.5.0.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2015 Michael Davis

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/pytest_asyncio-1.0.0.dist-info/licenses/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/rich-13.9.4.dist-info/LICENSE
```
Copyright (c) 2020 Will McGugan

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/rsa-4.9.1.dist-info/LICENSE
```
Copyright 2011 Sybren A. Stüvel <sybren@stuvel.eu>

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

   https://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/paho_mqtt-2.1.0.dist-info/licenses/LICENSE.txt
```
This project is dual licensed under the Eclipse Public License 2.0 and the
Eclipse Distribution License 1.0 as described in the epl-v20 and edl-v10 files.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/certifi-2025.7.14.dist-info/licenses/LICENSE
```
This package contains a modified version of ca-bundle.crt:

ca-bundle.crt -- Bundle of CA Root Certificates

This is a bundle of X.509 certificates of public Certificate Authorities
(CA). These were automatically extracted from Mozilla's root certificates
file (certdata.txt).  This file can be found in the mozilla source tree:
https://hg.mozilla.org/mozilla-central/file/tip/security/nss/lib/ckfw/builtins/certdata.txt
It contains the certificates in PEM format and therefore
can be directly used with curl / libcurl / php_curl, or with
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/async_timeout-5.0.1.dist-info/LICENSE
```
Copyright 2016-2020 aio-libs collaboration.

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

   http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/websockets-15.0.1.dist-info/LICENSE
```
Copyright (c) Aymeric Augustin and contributors

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

    * Redistributions of source code must retain the above copyright notice,
      this list of conditions and the following disclaimer.
    * Redistributions in binary form must reproduce the above copyright notice,
      this list of conditions and the following disclaimer in the documentation
      and/or other materials provided with the distribution.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/markdown_it_py-3.0.0.dist-info/LICENSE.markdown-it
```
Copyright (c) 2014 Vitaly Puzrin, Alex Kocharin.

Permission is hereby granted, free of charge, to any person
obtaining a copy of this software and associated documentation
files (the "Software"), to deal in the Software without
restriction, including without limitation the rights to use,
copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the
Software is furnished to do so, subject to the following
conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/markdown_it_py-3.0.0.dist-info/LICENSE
```
MIT License

Copyright (c) 2020 ExecutableBookProject

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/idna-3.10.dist-info/LICENSE.md
```
BSD 3-Clause License

Copyright (c) 2013-2024, Kim Davies and contributors.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

1. Redistributions of source code must retain the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/ecdsa-0.19.1.dist-info/LICENSE
```
"python-ecdsa" Copyright (c) 2010 Brian Warner

Portions written in 2005 by Peter Pearson and placed in the public domain.

Permission is hereby granted, free of charge, to any person
obtaining a copy of this software and associated documentation
files (the "Software"), to deal in the Software without
restriction, including without limitation the rights to use,
copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/pycparser-2.22.dist-info/LICENSE
```
pycparser -- A C parser in Python

Copyright (c) 2008-2022, Eli Bendersky
All rights reserved.

Redistribution and use in source and binary forms, with or without modification,
are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this 
  list of conditions and the following disclaimer.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/charset_normalizer-3.4.2.dist-info/licenses/LICENSE
```
MIT License

Copyright (c) 2025 TAHRI Ahmed R.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/httptools-0.6.4.dist-info/LICENSE
```
The MIT License

Copyright (c) 2015 MagicStack Inc.  http://magic.io

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/click-8.2.1.dist-info/licenses/LICENSE.txt
```
Copyright 2014 Pallets

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

1.  Redistributions of source code must retain the above copyright
    notice, this list of conditions and the following disclaimer.

2.  Redistributions in binary form must reproduce the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/prometheus_client-0.22.1.dist-info/licenses/LICENSE
```
                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/uvicorn-0.35.0.dist-info/licenses/LICENSE.md
```
Copyright © 2017-present, [Encode OSS Ltd](https://www.encode.io/).
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.

* Redistributions in binary form must reproduce the above copyright notice,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/sniffio-1.3.1.dist-info/LICENSE.MIT
```
The MIT License (MIT)

Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
the following conditions:

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/sniffio-1.3.1.dist-info/LICENSE
```
This software is made available under the terms of *either* of the
licenses found in LICENSE.APACHE2 or LICENSE.MIT. Contributions to are
made under the terms of *both* these licenses.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/sniffio-1.3.1.dist-info/LICENSE.APACHE2
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/annotated_types-0.7.0.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2022 the contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/python_dotenv-1.1.1.dist-info/licenses/LICENSE
```
Copyright (c) 2014, Saurabh Kumar (python-dotenv), 2013, Ted Tieken (django-dotenv-rw), 2013, Jacob Kaplan-Moss (django-dotenv)

Redistribution and use in source and binary forms, with or without modification,
are permitted provided that the following conditions are met:

- Redistributions of source code must retain the above copyright notice,
  this list of conditions and the following disclaimer.

- Redistributions in binary form must reproduce the above copyright notice,
  this list of conditions and the following disclaimer in the documentation
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/pluggy-1.6.0.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2015 holger krekel (rather uses bitbucket/hpk42)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/watchfiles-1.1.0.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2017, 2018, 2019, 2020, 2021, 2022 Samuel Colvin

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/six-1.17.0.dist-info/LICENSE
```
Copyright (c) 2010-2024 Benjamin Peterson

Permission is hereby granted, free of charge, to any person obtaining a copy of
this software and associated documentation files (the "Software"), to deal in
the Software without restriction, including without limitation the rights to
use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of
the Software, and to permit persons to whom the Software is furnished to do so,
subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/pyinstrument-5.0.3.dist-info/licenses/LICENSE
```
Copyright (c) 2014-2020, Joe Rickerby and contributors
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this
list of conditions and the following disclaimer.

2. Redistributions in binary form must reproduce the above copyright notice,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/starlette-0.47.1.dist-info/licenses/LICENSE.md
```
Copyright © 2018, [Encode OSS Ltd](https://www.encode.io/).
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.

* Redistributions in binary form must reproduce the above copyright notice,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/cryptography-45.0.5.dist-info/licenses/LICENSE.APACHE
```

                                 Apache License
                           Version 2.0, January 2004
                        https://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/cryptography-45.0.5.dist-info/licenses/LICENSE.BSD
```
Copyright (c) Individual contributors.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

    1. Redistributions of source code must retain the above copyright notice,
       this list of conditions and the following disclaimer.

    2. Redistributions in binary form must reproduce the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/cryptography-45.0.5.dist-info/licenses/LICENSE
```
This software is made available under the terms of *either* of the licenses
found in LICENSE.APACHE or LICENSE.BSD. Contributions to cryptography are made
under the terms of *both* these licenses.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/pydantic-2.11.7.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2017 to present Pydantic Services Inc. and individual contributors.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/.venv/lib/python3.12/site-packages/iniconfig-2.1.0.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2010 - 2023 Holger Krekel and others

Permission is hereby granted, free of charge, to any person obtaining a copy of
this software and associated documentation files (the "Software"), to deal in
the Software without restriction, including without limitation the rights to
use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies
of the Software, and to permit persons to whom the Software is furnished to do
so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/python_multipart-0.0.20.dist-info/licenses/LICENSE.txt
```
Copyright 2012, Andrew Dunham

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

   https://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/hf_xet-1.1.5.dist-info/licenses/LICENSE
```
                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/torch-2.3.0+cu121.dist-info/LICENSE
```
From PyTorch:

Copyright (c) 2016-     Facebook, Inc            (Adam Paszke)
Copyright (c) 2014-     Facebook, Inc            (Soumith Chintala)
Copyright (c) 2011-2014 Idiap Research Institute (Ronan Collobert)
Copyright (c) 2012-2014 Deepmind Technologies    (Koray Kavukcuoglu)
Copyright (c) 2011-2012 NEC Laboratories America (Koray Kavukcuoglu)
Copyright (c) 2011-2013 NYU                      (Clement Farabet)
Copyright (c) 2006-2010 NEC Laboratories America (Ronan Collobert, Leon Bottou, Iain Melvin, Jason Weston)
Copyright (c) 2006      Idiap Research Institute (Samy Bengio)
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/urllib3-2.5.0.dist-info/licenses/LICENSE.txt
```
MIT License

Copyright (c) 2008-2020 Andrey Petrov and contributors.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/h11-0.16.0.dist-info/licenses/LICENSE.txt
```
The MIT License (MIT)

Copyright (c) 2016 Nathaniel J. Smith <njs@pobox.com> and other contributors

Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/filelock-3.18.0.dist-info/licenses/LICENSE
```
This is free and unencumbered software released into the public domain.

Anyone is free to copy, modify, publish, use, compile, sell, or
distribute this software, either in source code form or as a compiled
binary, for any purpose, commercial or non-commercial, and by any
means.

In jurisdictions that recognize copyright laws, the author or authors
of this software dedicate any and all copyright interest in the
software to the public domain. We make this dedication for the benefit
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/scipy-1.16.0.dist-info/LICENSE.txt
```
Copyright (c) 2001-2002 Enthought, Inc. 2003, SciPy Developers.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions
are met:

1. Redistributions of source code must retain the above copyright
   notice, this list of conditions and the following disclaimer.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/cv2/LICENSE-3RD-PARTY.txt
```
OpenCV library is redistributed within opencv-python package.
This license applies to OpenCV binary in the directory cv2/.


                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/cv2/LICENSE.txt
```
MIT License

Copyright (c) Olli-Pekka Heinisuo

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/PyYAML-6.0.2.dist-info/LICENSE
```
Copyright (c) 2017-2021 Ingy döt Net
Copyright (c) 2006-2016 Kirill Simonov

Permission is hereby granted, free of charge, to any person obtaining a copy of
this software and associated documentation files (the "Software"), to deal in
the Software without restriction, including without limitation the rights to
use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies
of the Software, and to permit persons to whom the Software is furnished to do
so, subject to the following conditions:

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/asyncio_mqtt-0.16.2.dist-info/LICENSE
```
Copyright 2020 (c) SBT Instruments

Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.

2. Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.

3. Neither the name of the copyright holder nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/sympy/parsing/latex/LICENSE.txt
```
The MIT License (MIT)

Copyright 2016, latex2sympy

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/pip-25.1.1.dist-info/licenses/LICENSE.txt
```
Copyright (c) 2008-present The pip developers (see AUTHORS.txt file)

Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
the following conditions:

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/pyasn1-0.6.1.dist-info/LICENSE.rst
```
Copyright (c) 2005-2020, Ilya Etingof <etingof@gmail.com>
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

  * Redistributions of source code must retain the above copyright notice, 
    this list of conditions and the following disclaimer.

  * Redistributions in binary form must reproduce the above copyright notice,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/timm-1.0.17.dist-info/licenses/LICENSE
```
                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/fsspec-2025.5.1.dist-info/licenses/LICENSE
```
BSD 3-Clause License

Copyright (c) 2018, Martin Durant
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/typing_inspection-0.4.1.dist-info/licenses/LICENSE
```
MIT License

Copyright (c) Pydantic Services Inc. 2025 to present

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/numpy-1.26.4.dist-info/LICENSE.txt
```
Copyright (c) 2005-2023, NumPy Developers.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

    * Redistributions of source code must retain the above copyright
       notice, this list of conditions and the following disclaimer.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/sympy-1.14.0.dist-info/licenses/LICENSE
```
Copyright (c) 2006-2023 SymPy Development Team

All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

  a. Redistributions of source code must retain the above copyright notice,
     this list of conditions and the following disclaimer.
  b. Redistributions in binary form must reproduce the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/qdrant_client-1.14.3.dist-info/LICENSE
```
                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/pywavelets-1.8.0.dist-info/LICENSE
```
Copyright (c) 2006-2012 Filip Wasilewski <http://en.ig.ma/>
Copyright (c) 2012-2020 The PyWavelets Developers <https://github.com/PyWavelets/pywt>

Permission is hereby granted, free of charge, to any person obtaining a copy of
this software and associated documentation files (the "Software"), to deal in
the Software without restriction, including without limitation the rights to
use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies
of the Software, and to permit persons to whom the Software is furnished to do
so, subject to the following conditions:

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/httpcore-1.0.9.dist-info/licenses/LICENSE.md
```
Copyright © 2020, [Encode OSS Ltd](https://www.encode.io/).
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.

* Redistributions in binary form must reproduce the above copyright notice,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/mdurl-0.1.2.dist-info/LICENSE
```
Copyright (c) 2015 Vitaly Puzrin, Alex Kocharin.
Copyright (c) 2021 Taneli Hukkinen

Permission is hereby granted, free of charge, to any person
obtaining a copy of this software and associated documentation
files (the "Software"), to deal in the Software without
restriction, including without limitation the rights to use,
copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the
Software is furnished to do so, subject to the following
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/cffi-1.17.1.dist-info/LICENSE
```

Except when otherwise stated (look for LICENSE files in directories or
information at the beginning of each file) all software and
documentation is licensed as follows: 

    The MIT License

    Permission is hereby granted, free of charge, to any person 
    obtaining a copy of this software and associated documentation 
    files (the "Software"), to deal in the Software without 
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/uvloop-0.21.0.dist-info/LICENSE-APACHE
```
Copyright (C) 2016-present the uvloop authors and contributors.

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/uvloop-0.21.0.dist-info/LICENSE-MIT
```
The MIT License

Copyright (C) 2016-present the uvloop authors and contributors.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/requests-2.32.4.dist-info/licenses/LICENSE
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/protobuf-6.31.1.dist-info/LICENSE
```
Copyright 2008 Google Inc.  All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

    * Redistributions of source code must retain the above copyright
notice, this list of conditions and the following disclaimer.
    * Redistributions in binary form must reproduce the above
copyright notice, this list of conditions and the following disclaimer
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/pydantic_core-2.33.2.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2022 Samuel Colvin

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/mpmath-1.3.0.dist-info/LICENSE
```
Copyright (c) 2005-2021 Fredrik Johansson and mpmath contributors

All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

  a. Redistributions of source code must retain the above copyright notice,
     this list of conditions and the following disclaimer.
  b. Redistributions in binary form must reproduce the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/psycopg2_binary-2.9.10.dist-info/LICENSE
```
psycopg2 and the LGPL
---------------------

psycopg2 is free software: you can redistribute it and/or modify it
under the terms of the GNU Lesser General Public License as published
by the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

psycopg2 is distributed in the hope that it will be useful, but WITHOUT
ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/fastapi-0.116.1.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2018 Sebastián Ramírez

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/s3transfer-0.13.0.dist-info/LICENSE.txt
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/passlib-1.7.4.dist-info/LICENSE
```
.. -*- restructuredtext -*-

=====================
Copyrights & Licenses
=====================

Credits
=======
Passlib is primarily developed by Eli Collins.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/regex-2024.11.6.dist-info/LICENSE.txt
```
This work was derived from the 're' module of CPython 2.6 and CPython 3.1,
copyright (c) 1998-2001 by Secret Labs AB and licensed under CNRI's Python 1.6
license.

All additions and alterations are licensed under the Apache 2.0 License.


                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/packaging-25.0.dist-info/licenses/LICENSE.APACHE
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/packaging-25.0.dist-info/licenses/LICENSE.BSD
```
Copyright (c) Donald Stufft and individual contributors.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

    1. Redistributions of source code must retain the above copyright notice,
       this list of conditions and the following disclaimer.

    2. Redistributions in binary form must reproduce the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/packaging-25.0.dist-info/licenses/LICENSE
```
This software is made available under the terms of *either* of the licenses
found in LICENSE.APACHE or LICENSE.BSD. Contributions to this software is made
under the terms of *both* these licenses.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/anyio-4.9.0.dist-info/LICENSE
```
The MIT License (MIT)

Copyright (c) 2018 Alex Grönholm

Permission is hereby granted, free of charge, to any person obtaining a copy of
this software and associated documentation files (the "Software"), to deal in
the Software without restriction, including without limitation the rights to
use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of
the Software, and to permit persons to whom the Software is furnished to do so,
subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/typing_extensions-4.14.1.dist-info/licenses/LICENSE
```
A. HISTORY OF THE SOFTWARE
==========================

Python was created in the early 1990s by Guido van Rossum at Stichting
Mathematisch Centrum (CWI, see https://www.cwi.nl) in the Netherlands
as a successor of a language called ABC.  Guido remains Python's
principal author, although it includes many contributions from others.

In 1995, Guido continued his work on Python at the Corporation for
National Research Initiatives (CNRI, see https://www.cnri.reston.va.us)
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/hpack-4.1.0.dist-info/LICENSE
```
The MIT License (MIT)

Copyright (c) 2014 Cory Benfield

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/structlog-23.3.0.dist-info/licenses/LICENSE-APACHE
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/structlog-23.3.0.dist-info/licenses/LICENSE-MIT
```
The MIT License (MIT)

Copyright (c) 2013 Hynek Schlawack and the structlog contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/opencv_python_headless-4.11.0.86.dist-info/LICENSE-3RD-PARTY.txt
```
OpenCV library is redistributed within opencv-python package.
This license applies to OpenCV binary in the directory cv2/.


                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/opencv_python_headless-4.11.0.86.dist-info/LICENSE.txt
```
MIT License

Copyright (c) Olli-Pekka Heinisuo

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/ImageHash-4.3.2.dist-info/LICENSE
```
Copyright (c) 2013-2022, Johannes Buchner
All rights reserved.

Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:

    Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.
    Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/threadpoolctl-3.6.0.dist-info/licenses/LICENSE
```
Copyright (c) 2019, threadpoolctl contributors

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

    * Redistributions of source code must retain the above copyright notice,
      this list of conditions and the following disclaimer.
    * Redistributions in binary form must reproduce the above copyright
      notice, this list of conditions and the following disclaimer in the
      documentation and/or other materials provided with the distribution.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/pygments-2.19.2.dist-info/licenses/LICENSE
```
Copyright (c) 2006-2022 by the respective authors (see AUTHORS file).
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

* Redistributions of source code must retain the above copyright
  notice, this list of conditions and the following disclaimer.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/einops-0.8.1.dist-info/licenses/LICENSE
```
MIT License

Copyright (c) 2018 Alex Rogozhnikov

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/opencv_python-4.11.0.86.dist-info/LICENSE-3RD-PARTY.txt
```
OpenCV library is redistributed within opencv-python package.
This license applies to OpenCV binary in the directory cv2/.


                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/opencv_python-4.11.0.86.dist-info/LICENSE.txt
```
MIT License

Copyright (c) Olli-Pekka Heinisuo

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/bcrypt-4.3.0.dist-info/LICENSE
```
                              Apache License
                        Version 2.0, January 2004
                     http://www.apache.org/licenses/

TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

1. Definitions.

   "License" shall mean the terms and conditions for use, reproduction,
   and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/botocore-1.39.4.dist-info/LICENSE.txt
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/aioredis-2.0.1.dist-info/LICENSE
```
The MIT License (MIT)

Copyright (c) 2014-2017 Alexey Popravka
Copyright (c) 2021 Sean Stewart

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/scenedetect-0.6.6.dist-info/LICENSE
```
BSD 3-Clause License

Copyright (C) 2024, Brandon Castellano

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this
   list of conditions and the following disclaimer.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/networkx-3.5.dist-info/licenses/LICENSE.txt
```
NetworkX is distributed with the 3-clause BSD license.

::

   Copyright (c) 2004-2025, NetworkX Developers
   Aric Hagberg <hagberg@lanl.gov>
   Dan Schult <dschult@colgate.edu>
   Pieter Swart <swart@lanl.gov>
   All rights reserved.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/hyperframe-6.1.0.dist-info/LICENSE
```
The MIT License (MIT)

Copyright (c) 2014 Cory Benfield

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/httpx-0.28.1.dist-info/licenses/LICENSE.md
```
Copyright © 2019, [Encode OSS Ltd](https://www.encode.io/).
All rights reserved.

Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.

* Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.

* Neither the name of the copyright holder nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/aiofiles-23.2.1.dist-info/licenses/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/python_jose-3.5.0.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2015 Michael Davis

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/transformers-4.50.0.dist-info/LICENSE
```
Copyright 2018- The Hugging Face team. All rights reserved.

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/rich-13.9.4.dist-info/LICENSE
```
Copyright (c) 2020 Will McGugan

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/rsa-4.9.1.dist-info/LICENSE
```
Copyright 2011 Sybren A. Stüvel <sybren@stuvel.eu>

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

   https://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/pynvml-11.5.0.dist-info/LICENSE.txt
```
Copyright (c) 2011-2021, NVIDIA Corporation.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.

* Redistributions in binary form must reproduce the above copyright notice,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/psutil-5.9.8.dist-info/LICENSE
```
BSD 3-Clause License

Copyright (c) 2009, Jay Loden, Dave Daeschler, Giampaolo Rodola
All rights reserved.

Redistribution and use in source and binary forms, with or without modification,
are permitted provided that the following conditions are met:

 * Redistributions of source code must retain the above copyright notice, this
   list of conditions and the following disclaimer.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/paho_mqtt-2.1.0.dist-info/licenses/LICENSE.txt
```
This project is dual licensed under the Eclipse Public License 2.0 and the
Eclipse Distribution License 1.0 as described in the epl-v20 and edl-v10 files.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/sentence_transformers-3.3.1.dist-info/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/h2-4.2.0.dist-info/LICENSE
```
The MIT License (MIT)

Copyright (c) 2015-2020 Cory Benfield and contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/certifi-2025.7.14.dist-info/licenses/LICENSE
```
This package contains a modified version of ca-bundle.crt:

ca-bundle.crt -- Bundle of CA Root Certificates

This is a bundle of X.509 certificates of public Certificate Authorities
(CA). These were automatically extracted from Mozilla's root certificates
file (certdata.txt).  This file can be found in the mozilla source tree:
https://hg.mozilla.org/mozilla-central/file/tip/security/nss/lib/ckfw/builtins/certdata.txt
It contains the certificates in PEM format and therefore
can be directly used with curl / libcurl / php_curl, or with
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/async_timeout-5.0.1.dist-info/LICENSE
```
Copyright 2016-2020 aio-libs collaboration.

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

   http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/websockets-15.0.1.dist-info/LICENSE
```
Copyright (c) Aymeric Augustin and contributors

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

    * Redistributions of source code must retain the above copyright notice,
      this list of conditions and the following disclaimer.
    * Redistributions in binary form must reproduce the above copyright notice,
      this list of conditions and the following disclaimer in the documentation
      and/or other materials provided with the distribution.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/markdown_it_py-3.0.0.dist-info/LICENSE.markdown-it
```
Copyright (c) 2014 Vitaly Puzrin, Alex Kocharin.

Permission is hereby granted, free of charge, to any person
obtaining a copy of this software and associated documentation
files (the "Software"), to deal in the Software without
restriction, including without limitation the rights to use,
copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the
Software is furnished to do so, subject to the following
conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/markdown_it_py-3.0.0.dist-info/LICENSE
```
MIT License

Copyright (c) 2020 ExecutableBookProject

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/MarkupSafe-3.0.2.dist-info/LICENSE.txt
```
Copyright 2010 Pallets

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

1.  Redistributions of source code must retain the above copyright
    notice, this list of conditions and the following disclaimer.

2.  Redistributions in binary form must reproduce the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/grpcio-1.73.1.dist-info/LICENSE
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/scipy/_lib/_uarray/LICENSE
```
BSD 3-Clause License

Copyright (c) 2018, Quansight-Labs
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/scipy/fft/_pocketfft/LICENSE.md
```
Copyright (C) 2010-2019 Max-Planck-Society
All rights reserved.

Redistribution and use in source and binary forms, with or without modification,
are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.
* Redistributions in binary form must reproduce the above copyright notice, this
  list of conditions and the following disclaimer in the documentation and/or
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/scipy/sparse/linalg/_eigen/arpack/COPYING
```

BSD Software License

Pertains to ARPACK and P_ARPACK

Copyright (c) 1996-2008 Rice University.
Developed by D.C. Sorensen, R.B. Lehoucq, C. Yang, and K. Maschhoff.
All rights reserved.

Arpack has been renamed to arpack-ng.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/idna-3.10.dist-info/LICENSE.md
```
BSD 3-Clause License

Copyright (c) 2013-2024, Kim Davies and contributors.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

1. Redistributions of source code must retain the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/ecdsa-0.19.1.dist-info/LICENSE
```
"python-ecdsa" Copyright (c) 2010 Brian Warner

Portions written in 2005 by Peter Pearson and placed in the public domain.

Permission is hereby granted, free of charge, to any person
obtaining a copy of this software and associated documentation
files (the "Software"), to deal in the Software without
restriction, including without limitation the rights to use,
copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/jinja2-3.1.6.dist-info/licenses/LICENSE.txt
```
Copyright 2007 Pallets

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

1.  Redistributions of source code must retain the above copyright
    notice, this list of conditions and the following disclaimer.

2.  Redistributions in binary form must reproduce the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/pycparser-2.22.dist-info/LICENSE
```
pycparser -- A C parser in Python

Copyright (c) 2008-2022, Eli Bendersky
All rights reserved.

Redistribution and use in source and binary forms, with or without modification,
are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this 
  list of conditions and the following disclaimer.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/charset_normalizer-3.4.2.dist-info/licenses/LICENSE
```
MIT License

Copyright (c) 2025 TAHRI Ahmed R.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/pillow-11.3.0.dist-info/licenses/LICENSE
```
The Python Imaging Library (PIL) is

    Copyright © 1997-2011 by Secret Labs AB
    Copyright © 1995-2011 by Fredrik Lundh and contributors

Pillow is the friendly PIL fork. It is

    Copyright © 2010 by Jeffrey A. Clark and contributors

Like PIL, Pillow is licensed under the open source MIT-CMU License:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/httptools-0.6.4.dist-info/LICENSE
```
The MIT License

Copyright (c) 2015 MagicStack Inc.  http://magic.io

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/click-8.2.1.dist-info/licenses/LICENSE.txt
```
Copyright 2014 Pallets

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

1.  Redistributions of source code must retain the above copyright
    notice, this list of conditions and the following disclaimer.

2.  Redistributions in binary form must reproduce the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/joblib-1.5.1.dist-info/licenses/LICENSE.txt
```
BSD 3-Clause License

Copyright (c) 2008-2021, The joblib developers.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/numpy/core/include/numpy/random/LICENSE.txt
```
  zlib License
  ------------

  Copyright (C) 2010 - 2019 ridiculous_fish, <libdivide@ridiculousfish.com>
  Copyright (C) 2016 - 2019 Kim Walisch, <kim.walisch@gmail.com>

  This software is provided 'as-is', without any express or implied
  warranty.  In no event will the authors be held liable for any damages
  arising from the use of this software.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/numpy/ma/LICENSE
```
* Copyright (c) 2006, University of Georgia and Pierre G.F. Gerard-Marchant
* All rights reserved.
* Redistribution and use in source and binary forms, with or without
* modification, are permitted provided that the following conditions are met:
*
*     * Redistributions of source code must retain the above copyright
*       notice, this list of conditions and the following disclaimer.
*     * Redistributions in binary form must reproduce the above copyright
*       notice, this list of conditions and the following disclaimer in the
*       documentation and/or other materials provided with the distribution.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/numpy/random/LICENSE.md
```
**This software is dual-licensed under the The University of Illinois/NCSA
Open Source License (NCSA) and The 3-Clause BSD License**

# NCSA Open Source License
**Copyright (c) 2019 Kevin Sheppard. All rights reserved.**

Developed by: Kevin Sheppard (<kevin.sheppard@economics.ox.ac.uk>,
<kevin.k.sheppard@gmail.com>)
[http://www.kevinsheppard.com](http://www.kevinsheppard.com)

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/prometheus_client-0.22.1.dist-info/licenses/LICENSE
```
                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/uvicorn-0.35.0.dist-info/licenses/LICENSE.md
```
Copyright © 2017-present, [Encode OSS Ltd](https://www.encode.io/).
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.

* Redistributions in binary form must reproduce the above copyright notice,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/sniffio-1.3.1.dist-info/LICENSE.MIT
```
The MIT License (MIT)

Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
the following conditions:

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/sniffio-1.3.1.dist-info/LICENSE
```
This software is made available under the terms of *either* of the
licenses found in LICENSE.APACHE2 or LICENSE.MIT. Contributions to are
made under the terms of *both* these licenses.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/sniffio-1.3.1.dist-info/LICENSE.APACHE2
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/annotated_types-0.7.0.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2022 the contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/portalocker-2.10.1.dist-info/LICENSE
```
Copyright 2022 Rick van Hattem

Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.

2. Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.

3. Neither the name of the copyright holder nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/python_dotenv-1.1.1.dist-info/licenses/LICENSE
```
Copyright (c) 2014, Saurabh Kumar (python-dotenv), 2013, Ted Tieken (django-dotenv-rw), 2013, Jacob Kaplan-Moss (django-dotenv)

Redistribution and use in source and binary forms, with or without modification,
are permitted provided that the following conditions are met:

- Redistributions of source code must retain the above copyright notice,
  this list of conditions and the following disclaimer.

- Redistributions in binary form must reproduce the above copyright notice,
  this list of conditions and the following disclaimer in the documentation
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/watchfiles-1.1.0.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2017, 2018, 2019, 2020, 2021, 2022 Samuel Colvin

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/six-1.17.0.dist-info/LICENSE
```
Copyright (c) 2010-2024 Benjamin Peterson

Permission is hereby granted, free of charge, to any person obtaining a copy of
this software and associated documentation files (the "Software"), to deal in
the Software without restriction, including without limitation the rights to
use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of
the Software, and to permit persons to whom the Software is furnished to do so,
subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/torchvision-0.18.0+cu121.dist-info/LICENSE
```
BSD 3-Clause License

Copyright (c) Soumith Chintala 2016, 
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/starlette-0.47.1.dist-info/licenses/LICENSE.md
```
Copyright © 2018, [Encode OSS Ltd](https://www.encode.io/).
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.

* Redistributions in binary form must reproduce the above copyright notice,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/scikit_learn-1.7.0.dist-info/COPYING
```
BSD 3-Clause License

Copyright (c) 2007-2024 The scikit-learn developers.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/sklearn/svm/src/liblinear/COPYRIGHT
```

Copyright (c) 2007-2014 The LIBLINEAR Project.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions
are met:

1. Redistributions of source code must retain the above copyright
notice, this list of conditions and the following disclaimer.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/sklearn/externals/array_api_compat/LICENSE
```
MIT License

Copyright (c) 2022 Consortium for Python Data API Standards

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/sklearn/externals/array_api_extra/LICENSE
```
MIT License

Copyright (c) 2024 Consortium for Python Data API Standards

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/platformdirs-4.3.8.dist-info/licenses/LICENSE
```
MIT License

Copyright (c) 2010-202x The platformdirs developers

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/boto3-1.39.4.dist-info/LICENSE
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/jmespath-1.0.0.dist-info/LICENSE.txt
```
Copyright (c) 2013 Amazon.com, Inc. or its affiliates.  All Rights Reserved

Permission is hereby granted, free of charge, to any person obtaining a
copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish, dis-
tribute, sublicense, and/or sell copies of the Software, and to permit
persons to whom the Software is furnished to do so, subject to the fol-
lowing conditions:

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/cryptography-45.0.5.dist-info/licenses/LICENSE.APACHE
```

                                 Apache License
                           Version 2.0, January 2004
                        https://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/cryptography-45.0.5.dist-info/licenses/LICENSE.BSD
```
Copyright (c) Individual contributors.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

    1. Redistributions of source code must retain the above copyright notice,
       this list of conditions and the following disclaimer.

    2. Redistributions in binary form must reproduce the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/cryptography-45.0.5.dist-info/licenses/LICENSE
```
This software is made available under the terms of *either* of the licenses
found in LICENSE.APACHE or LICENSE.BSD. Contributions to cryptography are made
under the terms of *both* these licenses.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/pydantic-2.11.7.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2017 to present Pydantic Services Inc. and individual contributors.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/python_dateutil-2.9.0.post0.dist-info/LICENSE
```
Copyright 2017- Paul Ganssle <paul@ganssle.io>
Copyright 2017- dateutil contributors (see AUTHORS file)

   Licensed under the Apache License, Version 2.0 (the "License");
   you may not use this file except in compliance with the License.
   You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/.venv/lib/python3.12/site-packages/huggingface_hub-0.33.4.dist-info/LICENSE
```
                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/LICENSE
```
                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/python_multipart-0.0.20.dist-info/licenses/LICENSE.txt
```
Copyright 2012, Andrew Dunham

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

   https://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/urllib3-2.5.0.dist-info/licenses/LICENSE.txt
```
MIT License

Copyright (c) 2008-2020 Andrey Petrov and contributors.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/h11-0.16.0.dist-info/licenses/LICENSE.txt
```
The MIT License (MIT)

Copyright (c) 2016 Nathaniel J. Smith <njs@pobox.com> and other contributors

Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/PyYAML-6.0.2.dist-info/LICENSE
```
Copyright (c) 2017-2021 Ingy döt Net
Copyright (c) 2006-2016 Kirill Simonov

Permission is hereby granted, free of charge, to any person obtaining a copy of
this software and associated documentation files (the "Software"), to deal in
the Software without restriction, including without limitation the rights to
use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies
of the Software, and to permit persons to whom the Software is furnished to do
so, subject to the following conditions:

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/asyncio_mqtt-0.16.2.dist-info/LICENSE
```
Copyright 2020 (c) SBT Instruments

Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.

2. Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.

3. Neither the name of the copyright holder nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/pip-25.1.1.dist-info/licenses/LICENSE.txt
```
Copyright (c) 2008-present The pip developers (see AUTHORS.txt file)

Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
the following conditions:

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/pyasn1-0.6.1.dist-info/LICENSE.rst
```
Copyright (c) 2005-2020, Ilya Etingof <etingof@gmail.com>
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

  * Redistributions of source code must retain the above copyright notice, 
    this list of conditions and the following disclaimer.

  * Redistributions in binary form must reproduce the above copyright notice,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/typing_inspection-0.4.1.dist-info/licenses/LICENSE
```
MIT License

Copyright (c) Pydantic Services Inc. 2025 to present

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/httpcore-1.0.9.dist-info/licenses/LICENSE.md
```
Copyright © 2020, [Encode OSS Ltd](https://www.encode.io/).
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.

* Redistributions in binary form must reproduce the above copyright notice,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/mdurl-0.1.2.dist-info/LICENSE
```
Copyright (c) 2015 Vitaly Puzrin, Alex Kocharin.
Copyright (c) 2021 Taneli Hukkinen

Permission is hereby granted, free of charge, to any person
obtaining a copy of this software and associated documentation
files (the "Software"), to deal in the Software without
restriction, including without limitation the rights to use,
copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the
Software is furnished to do so, subject to the following
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/cffi-1.17.1.dist-info/LICENSE
```

Except when otherwise stated (look for LICENSE files in directories or
information at the beginning of each file) all software and
documentation is licensed as follows: 

    The MIT License

    Permission is hereby granted, free of charge, to any person 
    obtaining a copy of this software and associated documentation 
    files (the "Software"), to deal in the Software without 
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/uvloop-0.21.0.dist-info/LICENSE-APACHE
```
Copyright (C) 2016-present the uvloop authors and contributors.

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/uvloop-0.21.0.dist-info/LICENSE-MIT
```
The MIT License

Copyright (C) 2016-present the uvloop authors and contributors.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/requests-2.32.4.dist-info/licenses/LICENSE
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/pydantic_core-2.33.2.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2022 Samuel Colvin

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/fastapi-0.116.1.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2018 Sebastián Ramírez

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/passlib-1.7.4.dist-info/LICENSE
```
.. -*- restructuredtext -*-

=====================
Copyrights & Licenses
=====================

Credits
=======
Passlib is primarily developed by Eli Collins.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/anyio-4.9.0.dist-info/LICENSE
```
The MIT License (MIT)

Copyright (c) 2018 Alex Grönholm

Permission is hereby granted, free of charge, to any person obtaining a copy of
this software and associated documentation files (the "Software"), to deal in
the Software without restriction, including without limitation the rights to
use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of
the Software, and to permit persons to whom the Software is furnished to do so,
subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/typing_extensions-4.14.1.dist-info/licenses/LICENSE
```
A. HISTORY OF THE SOFTWARE
==========================

Python was created in the early 1990s by Guido van Rossum at Stichting
Mathematisch Centrum (CWI, see https://www.cwi.nl) in the Netherlands
as a successor of a language called ABC.  Guido remains Python's
principal author, although it includes many contributions from others.

In 1995, Guido continued his work on Python at the Corporation for
National Research Initiatives (CNRI, see https://www.cnri.reston.va.us)
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/structlog-23.3.0.dist-info/licenses/LICENSE-APACHE
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/structlog-23.3.0.dist-info/licenses/LICENSE-MIT
```
The MIT License (MIT)

Copyright (c) 2013 Hynek Schlawack and the structlog contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/pygments-2.19.2.dist-info/licenses/LICENSE
```
Copyright (c) 2006-2022 by the respective authors (see AUTHORS file).
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

* Redistributions of source code must retain the above copyright
  notice, this list of conditions and the following disclaimer.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/bcrypt-4.3.0.dist-info/LICENSE
```
                              Apache License
                        Version 2.0, January 2004
                     http://www.apache.org/licenses/

TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

1. Definitions.

   "License" shall mean the terms and conditions for use, reproduction,
   and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/aioredis-2.0.1.dist-info/LICENSE
```
The MIT License (MIT)

Copyright (c) 2014-2017 Alexey Popravka
Copyright (c) 2021 Sean Stewart

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/httpx-0.28.1.dist-info/licenses/LICENSE.md
```
Copyright © 2019, [Encode OSS Ltd](https://www.encode.io/).
All rights reserved.

Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.

* Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.

* Neither the name of the copyright holder nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/aiofiles-23.2.1.dist-info/licenses/LICENSE
```
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/python_jose-3.5.0.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2015 Michael Davis

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/rich-13.9.4.dist-info/LICENSE
```
Copyright (c) 2020 Will McGugan

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/rsa-4.9.1.dist-info/LICENSE
```
Copyright 2011 Sybren A. Stüvel <sybren@stuvel.eu>

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

   https://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/paho_mqtt-2.1.0.dist-info/licenses/LICENSE.txt
```
This project is dual licensed under the Eclipse Public License 2.0 and the
Eclipse Distribution License 1.0 as described in the epl-v20 and edl-v10 files.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/certifi-2025.7.14.dist-info/licenses/LICENSE
```
This package contains a modified version of ca-bundle.crt:

ca-bundle.crt -- Bundle of CA Root Certificates

This is a bundle of X.509 certificates of public Certificate Authorities
(CA). These were automatically extracted from Mozilla's root certificates
file (certdata.txt).  This file can be found in the mozilla source tree:
https://hg.mozilla.org/mozilla-central/file/tip/security/nss/lib/ckfw/builtins/certdata.txt
It contains the certificates in PEM format and therefore
can be directly used with curl / libcurl / php_curl, or with
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/async_timeout-5.0.1.dist-info/LICENSE
```
Copyright 2016-2020 aio-libs collaboration.

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

   http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/websockets-15.0.1.dist-info/LICENSE
```
Copyright (c) Aymeric Augustin and contributors

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

    * Redistributions of source code must retain the above copyright notice,
      this list of conditions and the following disclaimer.
    * Redistributions in binary form must reproduce the above copyright notice,
      this list of conditions and the following disclaimer in the documentation
      and/or other materials provided with the distribution.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/markdown_it_py-3.0.0.dist-info/LICENSE.markdown-it
```
Copyright (c) 2014 Vitaly Puzrin, Alex Kocharin.

Permission is hereby granted, free of charge, to any person
obtaining a copy of this software and associated documentation
files (the "Software"), to deal in the Software without
restriction, including without limitation the rights to use,
copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the
Software is furnished to do so, subject to the following
conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/markdown_it_py-3.0.0.dist-info/LICENSE
```
MIT License

Copyright (c) 2020 ExecutableBookProject

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/idna-3.10.dist-info/LICENSE.md
```
BSD 3-Clause License

Copyright (c) 2013-2024, Kim Davies and contributors.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

1. Redistributions of source code must retain the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/ecdsa-0.19.1.dist-info/LICENSE
```
"python-ecdsa" Copyright (c) 2010 Brian Warner

Portions written in 2005 by Peter Pearson and placed in the public domain.

Permission is hereby granted, free of charge, to any person
obtaining a copy of this software and associated documentation
files (the "Software"), to deal in the Software without
restriction, including without limitation the rights to use,
copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/pycparser-2.22.dist-info/LICENSE
```
pycparser -- A C parser in Python

Copyright (c) 2008-2022, Eli Bendersky
All rights reserved.

Redistribution and use in source and binary forms, with or without modification,
are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this 
  list of conditions and the following disclaimer.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/charset_normalizer-3.4.2.dist-info/licenses/LICENSE
```
MIT License

Copyright (c) 2025 TAHRI Ahmed R.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/httptools-0.6.4.dist-info/LICENSE
```
The MIT License

Copyright (c) 2015 MagicStack Inc.  http://magic.io

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/click-8.2.1.dist-info/licenses/LICENSE.txt
```
Copyright 2014 Pallets

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

1.  Redistributions of source code must retain the above copyright
    notice, this list of conditions and the following disclaimer.

2.  Redistributions in binary form must reproduce the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/prometheus_client-0.22.1.dist-info/licenses/LICENSE
```
                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/uvicorn-0.35.0.dist-info/licenses/LICENSE.md
```
Copyright © 2017-present, [Encode OSS Ltd](https://www.encode.io/).
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.

* Redistributions in binary form must reproduce the above copyright notice,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/sniffio-1.3.1.dist-info/LICENSE.MIT
```
The MIT License (MIT)

Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
the following conditions:

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/sniffio-1.3.1.dist-info/LICENSE
```
This software is made available under the terms of *either* of the
licenses found in LICENSE.APACHE2 or LICENSE.MIT. Contributions to are
made under the terms of *both* these licenses.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/sniffio-1.3.1.dist-info/LICENSE.APACHE2
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/annotated_types-0.7.0.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2022 the contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/python_dotenv-1.1.1.dist-info/licenses/LICENSE
```
Copyright (c) 2014, Saurabh Kumar (python-dotenv), 2013, Ted Tieken (django-dotenv-rw), 2013, Jacob Kaplan-Moss (django-dotenv)

Redistribution and use in source and binary forms, with or without modification,
are permitted provided that the following conditions are met:

- Redistributions of source code must retain the above copyright notice,
  this list of conditions and the following disclaimer.

- Redistributions in binary form must reproduce the above copyright notice,
  this list of conditions and the following disclaimer in the documentation
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/watchfiles-1.1.0.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2017, 2018, 2019, 2020, 2021, 2022 Samuel Colvin

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/six-1.17.0.dist-info/LICENSE
```
Copyright (c) 2010-2024 Benjamin Peterson

Permission is hereby granted, free of charge, to any person obtaining a copy of
this software and associated documentation files (the "Software"), to deal in
the Software without restriction, including without limitation the rights to
use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of
the Software, and to permit persons to whom the Software is furnished to do so,
subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/starlette-0.47.1.dist-info/licenses/LICENSE.md
```
Copyright © 2018, [Encode OSS Ltd](https://www.encode.io/).
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.

* Redistributions in binary form must reproduce the above copyright notice,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/cryptography-45.0.5.dist-info/licenses/LICENSE.APACHE
```

                                 Apache License
                           Version 2.0, January 2004
                        https://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/cryptography-45.0.5.dist-info/licenses/LICENSE.BSD
```
Copyright (c) Individual contributors.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

    1. Redistributions of source code must retain the above copyright notice,
       this list of conditions and the following disclaimer.

    2. Redistributions in binary form must reproduce the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/cryptography-45.0.5.dist-info/licenses/LICENSE
```
This software is made available under the terms of *either* of the licenses
found in LICENSE.APACHE or LICENSE.BSD. Contributions to cryptography are made
under the terms of *both* these licenses.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/.venv/lib/python3.12/site-packages/pydantic-2.11.7.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2017 to present Pydantic Services Inc. and individual contributors.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/python_multipart-0.0.20.dist-info/licenses/LICENSE.txt
```
Copyright 2012, Andrew Dunham

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

   https://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/hf_xet-1.1.5.dist-info/licenses/LICENSE
```
                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/torch-2.3.0+cu121.dist-info/LICENSE
```
From PyTorch:

Copyright (c) 2016-     Facebook, Inc            (Adam Paszke)
Copyright (c) 2014-     Facebook, Inc            (Soumith Chintala)
Copyright (c) 2011-2014 Idiap Research Institute (Ronan Collobert)
Copyright (c) 2012-2014 Deepmind Technologies    (Koray Kavukcuoglu)
Copyright (c) 2011-2012 NEC Laboratories America (Koray Kavukcuoglu)
Copyright (c) 2011-2013 NYU                      (Clement Farabet)
Copyright (c) 2006-2010 NEC Laboratories America (Ronan Collobert, Leon Bottou, Iain Melvin, Jason Weston)
Copyright (c) 2006      Idiap Research Institute (Samy Bengio)
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/urllib3-2.5.0.dist-info/licenses/LICENSE.txt
```
MIT License

Copyright (c) 2008-2020 Andrey Petrov and contributors.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/h11-0.16.0.dist-info/licenses/LICENSE.txt
```
The MIT License (MIT)

Copyright (c) 2016 Nathaniel J. Smith <njs@pobox.com> and other contributors

Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/filelock-3.18.0.dist-info/licenses/LICENSE
```
This is free and unencumbered software released into the public domain.

Anyone is free to copy, modify, publish, use, compile, sell, or
distribute this software, either in source code form or as a compiled
binary, for any purpose, commercial or non-commercial, and by any
means.

In jurisdictions that recognize copyright laws, the author or authors
of this software dedicate any and all copyright interest in the
software to the public domain. We make this dedication for the benefit
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/scipy-1.16.0.dist-info/LICENSE.txt
```
Copyright (c) 2001-2002 Enthought, Inc. 2003, SciPy Developers.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions
are met:

1. Redistributions of source code must retain the above copyright
   notice, this list of conditions and the following disclaimer.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/cv2/LICENSE-3RD-PARTY.txt
```
OpenCV library is redistributed within opencv-python package.
This license applies to OpenCV binary in the directory cv2/.


                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/cv2/LICENSE.txt
```
MIT License

Copyright (c) Olli-Pekka Heinisuo

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/PyYAML-6.0.2.dist-info/LICENSE
```
Copyright (c) 2017-2021 Ingy döt Net
Copyright (c) 2006-2016 Kirill Simonov

Permission is hereby granted, free of charge, to any person obtaining a copy of
this software and associated documentation files (the "Software"), to deal in
the Software without restriction, including without limitation the rights to
use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies
of the Software, and to permit persons to whom the Software is furnished to do
so, subject to the following conditions:

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/timm-1.0.16.dist-info/licenses/LICENSE
```
                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/sympy/parsing/latex/LICENSE.txt
```
The MIT License (MIT)

Copyright 2016, latex2sympy

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/pip-25.1.1.dist-info/licenses/LICENSE.txt
```
Copyright (c) 2008-present The pip developers (see AUTHORS.txt file)

Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
the following conditions:

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/fsspec-2025.5.1.dist-info/licenses/LICENSE
```
BSD 3-Clause License

Copyright (c) 2018, Martin Durant
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/typing_inspection-0.4.1.dist-info/licenses/LICENSE
```
MIT License

Copyright (c) Pydantic Services Inc. 2025 to present

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/numpy-1.26.4.dist-info/LICENSE.txt
```
Copyright (c) 2005-2023, NumPy Developers.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

    * Redistributions of source code must retain the above copyright
       notice, this list of conditions and the following disclaimer.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/sympy-1.14.0.dist-info/licenses/LICENSE
```
Copyright (c) 2006-2023 SymPy Development Team

All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

  a. Redistributions of source code must retain the above copyright notice,
     this list of conditions and the following disclaimer.
  b. Redistributions in binary form must reproduce the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/pytest-8.4.1.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2004 Holger Krekel and others

Permission is hereby granted, free of charge, to any person obtaining a copy of
this software and associated documentation files (the "Software"), to deal in
the Software without restriction, including without limitation the rights to
use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies
of the Software, and to permit persons to whom the Software is furnished to do
so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/qdrant_client-1.14.3.dist-info/LICENSE
```
                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/httpcore-1.0.9.dist-info/licenses/LICENSE.md
```
Copyright © 2020, [Encode OSS Ltd](https://www.encode.io/).
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.

* Redistributions in binary form must reproduce the above copyright notice,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/mdurl-0.1.2.dist-info/LICENSE
```
Copyright (c) 2015 Vitaly Puzrin, Alex Kocharin.
Copyright (c) 2021 Taneli Hukkinen

Permission is hereby granted, free of charge, to any person
obtaining a copy of this software and associated documentation
files (the "Software"), to deal in the Software without
restriction, including without limitation the rights to use,
copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the
Software is furnished to do so, subject to the following
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/uvloop-0.21.0.dist-info/LICENSE-APACHE
```
Copyright (C) 2016-present the uvloop authors and contributors.

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/uvloop-0.21.0.dist-info/LICENSE-MIT
```
The MIT License

Copyright (C) 2016-present the uvloop authors and contributors.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/requests-2.32.4.dist-info/licenses/LICENSE
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/protobuf-6.31.1.dist-info/LICENSE
```
Copyright 2008 Google Inc.  All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

    * Redistributions of source code must retain the above copyright
notice, this list of conditions and the following disclaimer.
    * Redistributions in binary form must reproduce the above
copyright notice, this list of conditions and the following disclaimer
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/nodeenv-1.9.1.dist-info/LICENSE
```
Copyright (c) 2011, Eugene Kalinin.

Some rights reserved.

Redistribution and use in source and binary forms of the software as well
as documentation, with or without modification, are permitted provided
that the following conditions are met:

* Redistributions of source code must retain the above copyright
  notice, this list of conditions and the following disclaimer.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/pydantic_core-2.33.2.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2022 Samuel Colvin

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/pillow-11.2.1.dist-info/licenses/LICENSE
```
The Python Imaging Library (PIL) is

    Copyright © 1997-2011 by Secret Labs AB
    Copyright © 1995-2011 by Fredrik Lundh and contributors

Pillow is the friendly PIL fork. It is

    Copyright © 2010 by Jeffrey A. Clark and contributors

Like PIL, Pillow is licensed under the open source MIT-CMU License:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/mpmath-1.3.0.dist-info/LICENSE
```
Copyright (c) 2005-2021 Fredrik Johansson and mpmath contributors

All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

  a. Redistributions of source code must retain the above copyright notice,
     this list of conditions and the following disclaimer.
  b. Redistributions in binary form must reproduce the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/psycopg2_binary-2.9.10.dist-info/LICENSE
```
psycopg2 and the LGPL
---------------------

psycopg2 is free software: you can redistribute it and/or modify it
under the terms of the GNU Lesser General Public License as published
by the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

psycopg2 is distributed in the hope that it will be useful, but WITHOUT
ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/s3transfer-0.13.0.dist-info/LICENSE.txt
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/regex-2024.11.6.dist-info/LICENSE.txt
```
This work was derived from the 're' module of CPython 2.6 and CPython 3.1,
copyright (c) 1998-2001 by Secret Labs AB and licensed under CNRI's Python 1.6
license.

All additions and alterations are licensed under the Apache 2.0 License.


                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/cfgv-3.4.0.dist-info/LICENSE
```
Copyright (c) 2018 Anthony Sottile

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/packaging-25.0.dist-info/licenses/LICENSE.APACHE
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/packaging-25.0.dist-info/licenses/LICENSE.BSD
```
Copyright (c) Donald Stufft and individual contributors.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

    1. Redistributions of source code must retain the above copyright notice,
       this list of conditions and the following disclaimer.

    2. Redistributions in binary form must reproduce the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/packaging-25.0.dist-info/licenses/LICENSE
```
This software is made available under the terms of *either* of the licenses
found in LICENSE.APACHE or LICENSE.BSD. Contributions to this software is made
under the terms of *both* these licenses.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/anyio-4.9.0.dist-info/LICENSE
```
The MIT License (MIT)

Copyright (c) 2018 Alex Grönholm

Permission is hereby granted, free of charge, to any person obtaining a copy of
this software and associated documentation files (the "Software"), to deal in
the Software without restriction, including without limitation the rights to
use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of
the Software, and to permit persons to whom the Software is furnished to do so,
subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/starlette-0.46.2.dist-info/licenses/LICENSE.md
```
Copyright © 2018, [Encode OSS Ltd](https://www.encode.io/).
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.

* Redistributions in binary form must reproduce the above copyright notice,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/hpack-4.1.0.dist-info/LICENSE
```
The MIT License (MIT)

Copyright (c) 2014 Cory Benfield

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/opencv_python_headless-4.11.0.86.dist-info/LICENSE-3RD-PARTY.txt
```
OpenCV library is redistributed within opencv-python package.
This license applies to OpenCV binary in the directory cv2/.


                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/opencv_python_headless-4.11.0.86.dist-info/LICENSE.txt
```
MIT License

Copyright (c) Olli-Pekka Heinisuo

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/threadpoolctl-3.6.0.dist-info/licenses/LICENSE
```
Copyright (c) 2019, threadpoolctl contributors

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

    * Redistributions of source code must retain the above copyright notice,
      this list of conditions and the following disclaimer.
    * Redistributions in binary form must reproduce the above copyright
      notice, this list of conditions and the following disclaimer in the
      documentation and/or other materials provided with the distribution.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/uvicorn-0.34.3.dist-info/licenses/LICENSE.md
```
Copyright © 2017-present, [Encode OSS Ltd](https://www.encode.io/).
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.

* Redistributions in binary form must reproduce the above copyright notice,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/pygments-2.19.2.dist-info/licenses/LICENSE
```
Copyright (c) 2006-2022 by the respective authors (see AUTHORS file).
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

* Redistributions of source code must retain the above copyright
  notice, this list of conditions and the following disclaimer.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/einops-0.8.1.dist-info/licenses/LICENSE
```
MIT License

Copyright (c) 2018 Alex Rogozhnikov

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/pydantic_settings-2.10.1.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2022 Samuel Colvin and other contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/fastapi-0.115.14.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2018 Sebastián Ramírez

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/networkx-3.5.dist-info/licenses/LICENSE.txt
```
NetworkX is distributed with the 3-clause BSD license.

::

   Copyright (c) 2004-2025, NetworkX Developers
   Aric Hagberg <hagberg@lanl.gov>
   Dan Schult <dschult@colgate.edu>
   Pieter Swart <swart@lanl.gov>
   All rights reserved.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/hyperframe-6.1.0.dist-info/LICENSE
```
The MIT License (MIT)

Copyright (c) 2014 Cory Benfield

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/httpx-0.28.1.dist-info/licenses/LICENSE.md
```
Copyright © 2019, [Encode OSS Ltd](https://www.encode.io/).
All rights reserved.

Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.

* Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.

* Neither the name of the copyright holder nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/transformers-4.50.0.dist-info/LICENSE
```
Copyright 2018- The Hugging Face team. All rights reserved.

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/pytest_mock-3.14.1.dist-info/licenses/LICENSE
```
MIT License

Copyright (c) [2016] [Bruno Oliveira]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/rich-13.9.4.dist-info/LICENSE
```
Copyright (c) 2020 Will McGugan

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/pynvml-11.5.0.dist-info/LICENSE.txt
```
Copyright (c) 2011-2021, NVIDIA Corporation.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.

* Redistributions in binary form must reproduce the above copyright notice,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/pre_commit-4.2.0.dist-info/LICENSE
```
Copyright (c) 2014 pre-commit dev team: Anthony Sottile, Ken Struys

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/huggingface_hub-0.33.1.dist-info/LICENSE
```
                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/psutil-5.9.8.dist-info/LICENSE
```
BSD 3-Clause License

Copyright (c) 2009, Jay Loden, Dave Daeschler, Giampaolo Rodola
All rights reserved.

Redistribution and use in source and binary forms, with or without modification,
are permitted provided that the following conditions are met:

 * Redistributions of source code must retain the above copyright notice, this
   list of conditions and the following disclaimer.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/sentence_transformers-3.3.1.dist-info/LICENSE
```
                                Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/h2-4.2.0.dist-info/LICENSE
```
The MIT License (MIT)

Copyright (c) 2015-2020 Cory Benfield and contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/certifi-2025.6.15.dist-info/licenses/LICENSE
```
This package contains a modified version of ca-bundle.crt:

ca-bundle.crt -- Bundle of CA Root Certificates

This is a bundle of X.509 certificates of public Certificate Authorities
(CA). These were automatically extracted from Mozilla's root certificates
file (certdata.txt).  This file can be found in the mozilla source tree:
https://hg.mozilla.org/mozilla-central/file/tip/security/nss/lib/ckfw/builtins/certdata.txt
It contains the certificates in PEM format and therefore
can be directly used with curl / libcurl / php_curl, or with
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/virtualenv-20.31.2.dist-info/licenses/LICENSE
```
Copyright (c) 2020-202x The virtualenv developers

Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
the following conditions:

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/websockets-15.0.1.dist-info/LICENSE
```
Copyright (c) Aymeric Augustin and contributors

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

    * Redistributions of source code must retain the above copyright notice,
      this list of conditions and the following disclaimer.
    * Redistributions in binary form must reproduce the above copyright notice,
      this list of conditions and the following disclaimer in the documentation
      and/or other materials provided with the distribution.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/markdown_it_py-3.0.0.dist-info/LICENSE.markdown-it
```
Copyright (c) 2014 Vitaly Puzrin, Alex Kocharin.

Permission is hereby granted, free of charge, to any person
obtaining a copy of this software and associated documentation
files (the "Software"), to deal in the Software without
restriction, including without limitation the rights to use,
copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the
Software is furnished to do so, subject to the following
conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/markdown_it_py-3.0.0.dist-info/LICENSE
```
MIT License

Copyright (c) 2020 ExecutableBookProject

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/MarkupSafe-3.0.2.dist-info/LICENSE.txt
```
Copyright 2010 Pallets

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

1.  Redistributions of source code must retain the above copyright
    notice, this list of conditions and the following disclaimer.

2.  Redistributions in binary form must reproduce the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/grpcio-1.73.1.dist-info/LICENSE
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/scipy/_lib/_uarray/LICENSE
```
BSD 3-Clause License

Copyright (c) 2018, Quansight-Labs
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/scipy/fft/_pocketfft/LICENSE.md
```
Copyright (C) 2010-2019 Max-Planck-Society
All rights reserved.

Redistribution and use in source and binary forms, with or without modification,
are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.
* Redistributions in binary form must reproduce the above copyright notice, this
  list of conditions and the following disclaimer in the documentation and/or
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/scipy/sparse/linalg/_eigen/arpack/COPYING
```

BSD Software License

Pertains to ARPACK and P_ARPACK

Copyright (c) 1996-2008 Rice University.
Developed by D.C. Sorensen, R.B. Lehoucq, C. Yang, and K. Maschhoff.
All rights reserved.

Arpack has been renamed to arpack-ng.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/idna-3.10.dist-info/LICENSE.md
```
BSD 3-Clause License

Copyright (c) 2013-2024, Kim Davies and contributors.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

1. Redistributions of source code must retain the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/jinja2-3.1.6.dist-info/licenses/LICENSE.txt
```
Copyright 2007 Pallets

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

1.  Redistributions of source code must retain the above copyright
    notice, this list of conditions and the following disclaimer.

2.  Redistributions in binary form must reproduce the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/charset_normalizer-3.4.2.dist-info/licenses/LICENSE
```
MIT License

Copyright (c) 2025 TAHRI Ahmed R.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/distlib-0.3.9.dist-info/LICENSE.txt
```
A. HISTORY OF THE SOFTWARE
==========================

Python was created in the early 1990s by Guido van Rossum at Stichting
Mathematisch Centrum (CWI, see http://www.cwi.nl) in the Netherlands
as a successor of a language called ABC.  Guido remains Python's
principal author, although it includes many contributions from others.

In 1995, Guido continued his work on Python at the Corporation for
National Research Initiatives (CNRI, see http://www.cnri.reston.va.us)
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/httptools-0.6.4.dist-info/LICENSE
```
The MIT License

Copyright (c) 2015 MagicStack Inc.  http://magic.io

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/click-8.2.1.dist-info/licenses/LICENSE.txt
```
Copyright 2014 Pallets

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

1.  Redistributions of source code must retain the above copyright
    notice, this list of conditions and the following disclaimer.

2.  Redistributions in binary form must reproduce the above copyright
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/joblib-1.5.1.dist-info/licenses/LICENSE.txt
```
BSD 3-Clause License

Copyright (c) 2008-2021, The joblib developers.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/botocore-1.38.45.dist-info/LICENSE.txt
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/numpy/core/include/numpy/random/LICENSE.txt
```
  zlib License
  ------------

  Copyright (C) 2010 - 2019 ridiculous_fish, <libdivide@ridiculousfish.com>
  Copyright (C) 2016 - 2019 Kim Walisch, <kim.walisch@gmail.com>

  This software is provided 'as-is', without any express or implied
  warranty.  In no event will the authors be held liable for any damages
  arising from the use of this software.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/numpy/ma/LICENSE
```
* Copyright (c) 2006, University of Georgia and Pierre G.F. Gerard-Marchant
* All rights reserved.
* Redistribution and use in source and binary forms, with or without
* modification, are permitted provided that the following conditions are met:
*
*     * Redistributions of source code must retain the above copyright
*       notice, this list of conditions and the following disclaimer.
*     * Redistributions in binary form must reproduce the above copyright
*       notice, this list of conditions and the following disclaimer in the
*       documentation and/or other materials provided with the distribution.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/numpy/random/LICENSE.md
```
**This software is dual-licensed under the The University of Illinois/NCSA
Open Source License (NCSA) and The 3-Clause BSD License**

# NCSA Open Source License
**Copyright (c) 2019 Kevin Sheppard. All rights reserved.**

Developed by: Kevin Sheppard (<kevin.sheppard@economics.ox.ac.uk>,
<kevin.k.sheppard@gmail.com>)
[http://www.kevinsheppard.com](http://www.kevinsheppard.com)

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/identify-2.6.12.dist-info/LICENSE
```
Copyright (c) 2017 Chris Kuehl, Anthony Sottile

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/sniffio-1.3.1.dist-info/LICENSE.MIT
```
The MIT License (MIT)

Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
the following conditions:

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/sniffio-1.3.1.dist-info/LICENSE
```
This software is made available under the terms of *either* of the
licenses found in LICENSE.APACHE2 or LICENSE.MIT. Contributions to are
made under the terms of *both* these licenses.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/sniffio-1.3.1.dist-info/LICENSE.APACHE2
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/annotated_types-0.7.0.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2022 the contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/portalocker-2.10.1.dist-info/LICENSE
```
Copyright 2022 Rick van Hattem

Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.

2. Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.

3. Neither the name of the copyright holder nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/python_dotenv-1.1.1.dist-info/licenses/LICENSE
```
Copyright (c) 2014, Saurabh Kumar (python-dotenv), 2013, Ted Tieken (django-dotenv-rw), 2013, Jacob Kaplan-Moss (django-dotenv)

Redistribution and use in source and binary forms, with or without modification,
are permitted provided that the following conditions are met:

- Redistributions of source code must retain the above copyright notice,
  this list of conditions and the following disclaimer.

- Redistributions in binary form must reproduce the above copyright notice,
  this list of conditions and the following disclaimer in the documentation
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/pluggy-1.6.0.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2015 holger krekel (rather uses bitbucket/hpk42)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/watchfiles-1.1.0.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2017, 2018, 2019, 2020, 2021, 2022 Samuel Colvin

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/six-1.17.0.dist-info/LICENSE
```
Copyright (c) 2010-2024 Benjamin Peterson

Permission is hereby granted, free of charge, to any person obtaining a copy of
this software and associated documentation files (the "Software"), to deal in
the Software without restriction, including without limitation the rights to
use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of
the Software, and to permit persons to whom the Software is furnished to do so,
subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/torchvision-0.18.0+cu121.dist-info/LICENSE
```
BSD 3-Clause License

Copyright (c) Soumith Chintala 2016, 
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/scikit_learn-1.7.0.dist-info/COPYING
```
BSD 3-Clause License

Copyright (c) 2007-2024 The scikit-learn developers.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/typing_extensions-4.14.0.dist-info/licenses/LICENSE
```
A. HISTORY OF THE SOFTWARE
==========================

Python was created in the early 1990s by Guido van Rossum at Stichting
Mathematisch Centrum (CWI, see https://www.cwi.nl) in the Netherlands
as a successor of a language called ABC.  Guido remains Python's
principal author, although it includes many contributions from others.

In 1995, Guido continued his work on Python at the Corporation for
National Research Initiatives (CNRI, see https://www.cnri.reston.va.us)
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/boto3-1.38.45.dist-info/LICENSE
```

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/sklearn/svm/src/liblinear/COPYRIGHT
```

Copyright (c) 2007-2014 The LIBLINEAR Project.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions
are met:

1. Redistributions of source code must retain the above copyright
notice, this list of conditions and the following disclaimer.
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/sklearn/externals/array_api_compat/LICENSE
```
MIT License

Copyright (c) 2022 Consortium for Python Data API Standards

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/sklearn/externals/array_api_extra/LICENSE
```
MIT License

Copyright (c) 2024 Consortium for Python Data API Standards

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/platformdirs-4.3.8.dist-info/licenses/LICENSE
```
MIT License

Copyright (c) 2010-202x The platformdirs developers

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/jmespath-1.0.0.dist-info/LICENSE.txt
```
Copyright (c) 2013 Amazon.com, Inc. or its affiliates.  All Rights Reserved

Permission is hereby granted, free of charge, to any person obtaining a
copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish, dis-
tribute, sublicense, and/or sell copies of the Software, and to permit
persons to whom the Software is furnished to do so, subject to the fol-
lowing conditions:

```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/pydantic-2.11.7.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2017 to present Pydantic Services Inc. and individual contributors.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/iniconfig-2.1.0.dist-info/licenses/LICENSE
```
The MIT License (MIT)

Copyright (c) 2010 - 2023 Holger Krekel and others

Permission is hereby granted, free of charge, to any person obtaining a copy of
this software and associated documentation files (the "Software"), to deal in
the Software without restriction, including without limitation the rights to
use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies
of the Software, and to permit persons to whom the Software is furnished to do
so, subject to the following conditions:
```

### Found: /home/quantium/labs/oriane/ExtractionPipeline/api/search/.venv/lib/python3.12/site-packages/python_dateutil-2.9.0.post0.dist-info/LICENSE
```
Copyright 2017- Paul Ganssle <paul@ganssle.io>
Copyright 2017- dateutil contributors (see AUTHORS file)

   Licensed under the Apache License, Version 2.0 (the "License");
   you may not use this file except in compliance with the License.
   You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
```


## Recommendations

1. **Regular Updates:** Keep all dependencies updated to their latest stable versions
2. **Security Monitoring:** Set up automated security scanning in CI/CD pipeline
3. **License Compliance:** Review all licenses for compatibility with your project
4. **Vulnerability Management:** Address any identified CVEs promptly
5. **Documentation:** Maintain up-to-date dependency documentation

## Next Steps

1. Review all identified vulnerabilities
2. Update vulnerable packages to safe versions
3. Verify license compatibility
4. Implement automated dependency scanning
5. Schedule regular dependency audits

---
*This report was generated by the automated dependency audit script.*
