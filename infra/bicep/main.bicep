@description('Deployment location')
param location string = resourceGroup().location

@description('Environment name')
param environmentName string = 'dev'

resource la 'Microsoft.OperationalInsights/workspaces@2023-09-01' = {
  name: 'log-${environmentName}'
  location: location
  properties: {
    sku: {
      name: 'PerGB2018'
    }
  }
}

output logAnalyticsName string = la.name
