# Azure Setup Script - Run this to create all Azure resources
# Make sure you're logged in: az login

Write-Host "Creating Azure Resources for Heart Attack System..." -ForegroundColor Cyan

# Variables - CUSTOMIZE THESE
$subscriptionId = "<YOUR_SUBSCRIPTION_ID>"  # Get from: az account list
$resourceGroup = "rg-heartattack-dev"
$location = "eastus"
$acrName = "acrheartatackrezaiguia"  # Must be globally unique, lowercase, no special chars
$appPlanName = "plan-heartattack"
$appNameStaging = "app-heartattack-staging-g5"
$appNameProd = "app-heartattack-prod-g5"

# Set subscription
Write-Host "Setting subscription..." -ForegroundColor Yellow
az account set --subscription $subscriptionId

# Create Resource Group
Write-Host "Creating resource group..." -ForegroundColor Yellow
az group create --name $resourceGroup --location $location

# Create Container Registry
Write-Host "Creating Azure Container Registry..." -ForegroundColor Yellow
az acr create `
  --resource-group $resourceGroup `
  --name $acrName `
  --sku Basic `
  --admin-enabled true

# Get ACR credentials (save these!)
Write-Host "`nACR Credentials (SAVE THESE):" -ForegroundColor Green
az acr credential show --name $acrName --resource-group $resourceGroup

# Create App Service Plan
Write-Host "`nCreating App Service Plan..." -ForegroundColor Yellow
az appservice plan create `
  --name $appPlanName `
  --resource-group $resourceGroup `
  --is-linux `
  --sku B1

# Create Web App - Staging
Write-Host "Creating Staging Web App..." -ForegroundColor Yellow
az webapp create `
  --resource-group $resourceGroup `
  --plan $appPlanName `
  --name $appNameStaging `
  --deployment-container-image-name "$acrName.azurecr.io/heartattack:latest"

# Create Web App - Production
Write-Host "Creating Production Web App..." -ForegroundColor Yellow
az webapp create `
  --resource-group $resourceGroup `
  --plan $appPlanName `
  --name $appNameProd `
  --deployment-container-image-name "$acrName.azurecr.io/heartattack:latest"

# Configure Staging
Write-Host "Configuring Staging environment..." -ForegroundColor Yellow
az webapp config appsettings set `
  --resource-group $resourceGroup `
  --name $appNameStaging `
  --settings WEBSITES_PORT=5000 FLASK_ENV=staging

# Configure Production
Write-Host "Configuring Production environment..." -ForegroundColor Yellow
az webapp config appsettings set `
  --resource-group $resourceGroup `
  --name $appNameProd `
  --settings WEBSITES_PORT=5000 FLASK_ENV=production

# Enable logging
Write-Host "Enabling container logging..." -ForegroundColor Yellow
az webapp log config --name $appNameStaging --resource-group $resourceGroup --docker-container-logging filesystem
az webapp log config --name $appNameProd --resource-group $resourceGroup --docker-container-logging filesystem

Write-Host "`n✅ SETUP COMPLETE!" -ForegroundColor Green
Write-Host "`nYour URLs:" -ForegroundColor Cyan
Write-Host "Staging:    https://$appNameStaging.azurewebsites.net" -ForegroundColor White
Write-Host "Production: https://$appNameProd.azurewebsites.net" -ForegroundColor White
Write-Host "`nNext: Configure Service Connections in Azure DevOps" -ForegroundColor Yellow
