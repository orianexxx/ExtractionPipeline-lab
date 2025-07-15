#!/bin/bash

# =============================================================================
# Audit and List Hard-Coded Domains and Certificate Placeholders
# =============================================================================
# This script searches the repository for hard-coded domain names and
# certificate placeholders that need to be replaced with correct values.
# =============================================================================

set -euo pipefail

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Logging functions
log_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

log_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Function to search for patterns and format output
search_and_format() {
    local pattern="$1"
    local description="$2"
    
    log_info "Searching for: $description"
    
    # Search for the pattern in all relevant files
    grep -r "$pattern" . \
        --exclude-dir=.git \
        --exclude-dir=node_modules \
        --exclude-dir=__pycache__ \
        --exclude-dir=.pytest_cache \
        --exclude="*.pyc" \
        --exclude="*.log" \
        --exclude="audit_hard_coded_values.sh" \
        -n 2>/dev/null | while IFS=: read -r file line_num content; do
        
        # Clean up the file path
        file_path=$(echo "$file" | sed 's|^\./||')
        
        # Extract the matched value from the content
        matched_value=$(echo "$content" | grep -o "$pattern" | head -1)
        
        echo "$file_path:$line_num:$matched_value"
    done
}

# Main audit function
main() {
    log_info "Starting audit of hard-coded domains and certificate placeholders..."
    echo ""
    
    # Create temporary files to store results
    temp_file=$(mktemp)
    
    # Search for each pattern
    {
        echo "# Hard-coded Domain and Certificate Audit Results"
        echo ""
        echo "| File | Line | Wrong Value | Correct Value |"
        echo "|------|------|-------------|---------------|"
        
        # Search for search.ai.qdrant.admin.oriane.xyz
        search_and_format "search\.ai\.qdrant\.admin\.oriane\.xyz" "search.ai.qdrant.admin.oriane.xyz domain" | while IFS=: read -r file line_num matched_value; do
            echo "| $file | $line_num | $matched_value | search.ai.admin.oriane.xyz |"
        done
        
        # Search for pipeline.api.qdrant.admin.oriane.xyz
        search_and_format "pipeline\.api\.qdrant\.admin\.oriane\.xyz" "pipeline.api.qdrant.admin.oriane.xyz domain" | while IFS=: read -r file line_num matched_value; do
            echo "| $file | $line_num | $matched_value | pipeline.api.admin.oriane.xyz |"
        done
        
        # Search for any qdrant.admin.oriane.xyz subdomain
        search_and_format "[a-zA-Z0-9.-]*\.qdrant\.admin\.oriane\.xyz" "qdrant.admin.oriane.xyz subdomains" | while IFS=: read -r file line_num matched_value; do
            # Skip if it's already correct (admin.oriane.xyz)
            if [[ "$matched_value" != *"qdrant.admin.oriane.xyz"* ]]; then
                continue
            fi
            
            # Suggest correction by removing .qdrant
            correct_value=$(echo "$matched_value" | sed 's/\.qdrant\.admin\.oriane\.xyz/.admin.oriane.xyz/')
            echo "| $file | $line_num | $matched_value | $correct_value |"
        done
        
        # Search for qdrant.admin.oriane.xyz in QDRANT_URL configs
        search_and_format "qdrant\.admin\.oriane\.xyz" "qdrant.admin.oriane.xyz in QDRANT_URL" | while IFS=: read -r file line_num matched_value; do
            # Only process if it's in a QDRANT_URL context
            if grep -q "QDRANT_URL" "$file"; then
                echo "| $file | $line_num | http://qdrant.admin.oriane.xyz:6333/ | https://qdrant.admin.oriane.xyz:6333/ |"
            fi
        done
        
        # Search for YOUR_CERTIFICATE_ARN placeholder
        search_and_format "YOUR_CERTIFICATE_ARN" "Certificate ARN placeholder" | while IFS=: read -r file line_num matched_value; do
            echo "| $file | $line_num | $matched_value | \${CERTIFICATE_ARN} |"
        done
        
        # Search for YOUR_CERT_ID placeholder
        search_and_format "YOUR_CERT_ID" "Certificate ID placeholder" | while IFS=: read -r file line_num matched_value; do
            echo "| $file | $line_num | $matched_value | \${CERT_ID} |"
        done
        
        # Search for search.ai. pattern (broader search)
        search_and_format "search\.ai\." "search.ai. pattern" | while IFS=: read -r file line_num matched_value; do
            # Only process if it contains the problematic domain
            if [[ "$matched_value" == *"search.ai.qdrant.admin.oriane.xyz"* ]]; then
                echo "| $file | $line_num | $matched_value | search.ai.admin.oriane.xyz |"
            fi
        done
        
        # Search for development/test emails
        search_and_format "alex@oriane\.xyz" "Development email" | while IFS=: read -r file line_num matched_value; do
            echo "| $file | $line_num | $matched_value | \${MAINTAINER_EMAIL} |"
        done
        
        # Search for dev.app.oriane.xyz
        search_and_format "dev\.app\.oriane\.xyz" "Development app domain" | while IFS=: read -r file line_num matched_value; do
            echo "| $file | $line_num | https://dev.app.oriane.xyz/ | https://app.admin.oriane.xyz/ |"
        done
        
    } > "$temp_file"
    
    # Display results
    cat "$temp_file"
    
    # Clean up
    rm -f "$temp_file"
    
    echo ""
    log_info "Audit completed. Review the table above for all hard-coded values that need to be corrected."
    log_warning "Make sure to replace these values with the correct production values before deployment."
}

# Run main function
main "$@"
