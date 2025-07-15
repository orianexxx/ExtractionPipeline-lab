# Hard-coded Domain and Certificate Audit Results

This report contains all hard-coded domains and certificate placeholders that need to be replaced with correct values for production deployment.

## Summary of Issues Found

- **search.ai.qdrant.admin.oriane.xyz** should be **search.ai.admin.oriane.xyz**
- **pipeline.api.qdrant.admin.oriane.xyz** should be **pipeline.api.admin.oriane.xyz**
- **YOUR_CERTIFICATE_ARN** should be replaced with actual certificate ARN
- **qdrant.admin.oriane.xyz** in QDRANT_URL should remain as is (this is correct)
- **dev.app.oriane.xyz** should be **app.admin.oriane.xyz**
- **alex@oriane.xyz** should be parameterized

## Detailed File-by-File Audit

| File | Line | Wrong Value | Correct Value |
|------|------|-------------|---------------|
| api/search/k8s/ingress.yaml | 17 | search.ai.qdrant.admin.oriane.xyz | search.ai.admin.oriane.xyz |
| api/search/k8s/ingress.yaml | 27 | search.ai.qdrant.admin.oriane.xyz | search.ai.admin.oriane.xyz |
| api/search/k8s/ingress.yaml | 12 | YOUR_CERTIFICATE_ARN | ${CERTIFICATE_ARN} |
| api/pipeline/k8s/ingress.yaml | 17 | pipeline.api.qdrant.admin.oriane.xyz | pipeline.api.admin.oriane.xyz |
| api/pipeline/k8s/ingress.yaml | 27 | pipeline.api.qdrant.admin.oriane.xyz | pipeline.api.admin.oriane.xyz |
| api/pipeline/k8s/ingress.yaml | 12 | YOUR_CERTIFICATE_ARN | ${CERTIFICATE_ARN} |
| api/search/deploy-with-domains.sh | 8 | search.ai.qdrant.admin.oriane.xyz | search.ai.admin.oriane.xyz |
| api/search/deploy-with-domains.sh | 19 | search.ai.qdrant.admin.oriane.xyz | search.ai.admin.oriane.xyz |
| api/search/deploy-with-domains.sh | 150 | YOUR_CERTIFICATE_ARN | ${SEARCH_CERT_ARN} |
| api/search/deploy-with-domains.sh | 153 | YOUR_CERTIFICATE_ARN | ${PIPELINE_CERT_ARN} |
| api/search/resume-deployment.sh | 17 | search.ai.qdrant.admin.oriane.xyz | search.ai.admin.oriane.xyz |
| api/search/CUSTOM-DOMAIN-SETUP.md | 8 | search.ai.qdrant.admin.oriane.xyz | search.ai.admin.oriane.xyz |
| api/search/CUSTOM-DOMAIN-SETUP.md | 60 | search.ai.qdrant.admin.oriane.xyz | search.ai.admin.oriane.xyz |
| api/search/CUSTOM-DOMAIN-SETUP.md | 68 | search.ai.qdrant.admin.oriane.xyz | search.ai.admin.oriane.xyz |
| api/search/CUSTOM-DOMAIN-SETUP.md | 118 | search.ai.qdrant.admin.oriane.xyz | search.ai.admin.oriane.xyz |
| api/search/Dockerfile | 7 | alex@oriane.xyz | ${MAINTAINER_EMAIL} |
| api/search/Dockerfile2 | 12 | alex@oriane.xyz | ${MAINTAINER_EMAIL} |
| api/search/.env.sample | 10 | https://dev.app.oriane.xyz/ | https://app.admin.oriane.xyz/ |
| api/search/config/.env.sample | 10 | https://dev.app.oriane.xyz/ | https://app.admin.oriane.xyz/ |

## Files That Are Correct (No Changes Needed)

The following files contain `qdrant.admin.oriane.xyz` but these are correct as they refer to the actual Qdrant database service:

- `api/pipeline/deploy/kubernetes/configmap.yaml` - Line 66: `QDRANT_URL: "http://qdrant.admin.oriane.xyz:6333/"` (correct)

## Priority Actions Required

### High Priority (Breaks functionality)
1. **Ingress YAML files** - Fix domain names and certificate ARN placeholders
2. **Deployment scripts** - Replace certificate ARN placeholders with actual values

### Medium Priority (Documentation/Configuration)
1. **Documentation files** - Update domain references in README and setup guides
2. **Environment samples** - Update development URLs to production URLs

### Low Priority (Cosmetic)
1. **Dockerfile labels** - Replace hardcoded maintainer email with variable

## Recommended Fix Commands

```bash
# Fix search API ingress
sed -i 's/search\.ai\.qdrant\.admin\.oriane\.xyz/search.ai.admin.oriane.xyz/g' api/search/k8s/ingress.yaml

# Fix pipeline API ingress  
sed -i 's/pipeline\.api\.qdrant\.admin\.oriane\.xyz/pipeline.api.admin.oriane.xyz/g' api/pipeline/k8s/ingress.yaml

# Fix deployment scripts
sed -i 's/search\.ai\.qdrant\.admin\.oriane\.xyz/search.ai.admin.oriane.xyz/g' api/search/deploy-with-domains.sh
sed -i 's/search\.ai\.qdrant\.admin\.oriane\.xyz/search.ai.admin.oriane.xyz/g' api/search/resume-deployment.sh

# Fix documentation
sed -i 's/search\.ai\.qdrant\.admin\.oriane\.xyz/search.ai.admin.oriane.xyz/g' api/search/CUSTOM-DOMAIN-SETUP.md

# Fix environment samples
sed -i 's|https://dev\.app\.oriane\.xyz/|https://app.admin.oriane.xyz/|g' api/search/.env.sample
sed -i 's|https://dev\.app\.oriane\.xyz/|https://app.admin.oriane.xyz/|g' api/search/config/.env.sample

# Certificate ARN placeholders will need to be replaced with actual values during deployment
```

## Notes

- The certificate ARN placeholders (`YOUR_CERTIFICATE_ARN`) should be replaced with the actual certificate ARN values during deployment
- The `qdrant.admin.oriane.xyz` entries in QDRANT_URL configurations are correct and should NOT be changed
- All domain fixes remove the `.qdrant` portion from the domain names
- Environment sample files should be updated to use production URLs instead of development URLs

## Files Requiring Manual Review

Some files may require manual review for context-specific changes:
- Deployment scripts that use certificate ARN variables
- Documentation that references specific deployment scenarios
- Configuration files that might have environment-specific settings
