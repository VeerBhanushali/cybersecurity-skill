# Verified ZAP Authentication YAML Configurations (`repos/zaproxy`)

## 1. JSON Login + Bearer Header (`{%json:access_token%}`)
```yaml
      authentication:
        method: "json"
        parameters:
          loginPageUrl: "https://staging.example.com/api/login"
          loginRequestUrl: "https://staging.example.com/api/login"
          loginRequestBody: '{"email":"YOUR_USERNAME","password":"YOUR_PASSWORD"}'
        verification:
          method: "poll"
          loggedInRegex: "\\Q\"id\":\\E"
          pollFrequency: 60
          pollUnits: "requests"
          pollUrl: "https://staging.example.com/api/me"
      sessionManagement:
        method: "headers"
        parameters:
          Authorization: "Bearer {%json:access_token%}"
      users:
        - name: "test-user"
          credentials:
            username: "YOUR_USERNAME"
            password: "YOUR_PASSWORD"
```

## 2. OAuth2 Grant (`password` or `client_credentials`)
```yaml
      authentication:
        method: "oauth2"
        parameters:
          grantType: "password"
          tokenEndpoint: "https://auth.staging.example.com/oauth/token"
          clientId: "YOUR_CLIENT_ID"
          clientSecret: "YOUR_API_KEY"
        verification:
          method: "autodetect"
      sessionManagement:
        method: "headers"
        parameters:
          Authorization: "Bearer {%json:access_token%}"
```

## 3. Headless Browser Auth (SPAs & Shadow DOM)
```yaml
      authentication:
        method: "browser"
        parameters:
          loginPageUrl: "https://staging.example.com/login"
          loginPageWait: 5
          browserId: "firefox-headless"
        verification:
          method: "autodetect"
      sessionManagement:
        method: "autodetect"
```
*(For multi-step modals or blocking UIs, attach a `.zst` Zest client script job before `spiderClient` / `spiderAjax`.)*
