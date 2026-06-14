const { contextBridge, ipcRenderer, webUtils } = require('electron')

contextBridge.exposeInMainWorld('daedalusDesktop', {
  getConnection: profile => ipcRenderer.invoke('daedalus:connection', profile),
  revalidateConnection: () => ipcRenderer.invoke('daedalus:connection:revalidate'),
  touchBackend: profile => ipcRenderer.invoke('daedalus:backend:touch', profile),
  getGatewayWsUrl: profile => ipcRenderer.invoke('daedalus:gateway:ws-url', profile),
  openSessionWindow: (sessionId, opts) => ipcRenderer.invoke('daedalus:window:openSession', sessionId, opts),
  getBootProgress: () => ipcRenderer.invoke('daedalus:boot-progress:get'),
  getConnectionConfig: profile => ipcRenderer.invoke('daedalus:connection-config:get', profile),
  saveConnectionConfig: payload => ipcRenderer.invoke('daedalus:connection-config:save', payload),
  applyConnectionConfig: payload => ipcRenderer.invoke('daedalus:connection-config:apply', payload),
  testConnectionConfig: payload => ipcRenderer.invoke('daedalus:connection-config:test', payload),
  probeConnectionConfig: remoteUrl => ipcRenderer.invoke('daedalus:connection-config:probe', remoteUrl),
  oauthLoginConnectionConfig: remoteUrl => ipcRenderer.invoke('daedalus:connection-config:oauth-login', remoteUrl),
  oauthLogoutConnectionConfig: remoteUrl => ipcRenderer.invoke('daedalus:connection-config:oauth-logout', remoteUrl),
  profile: {
    get: () => ipcRenderer.invoke('daedalus:profile:get'),
    set: name => ipcRenderer.invoke('daedalus:profile:set', name)
  },
  api: request => ipcRenderer.invoke('daedalus:api', request),
  notify: payload => ipcRenderer.invoke('daedalus:notify', payload),
  requestMicrophoneAccess: () => ipcRenderer.invoke('daedalus:requestMicrophoneAccess'),
  readFileDataUrl: filePath => ipcRenderer.invoke('daedalus:readFileDataUrl', filePath),
  readFileText: filePath => ipcRenderer.invoke('daedalus:readFileText', filePath),
  selectPaths: options => ipcRenderer.invoke('daedalus:selectPaths', options),
  writeClipboard: text => ipcRenderer.invoke('daedalus:writeClipboard', text),
  saveImageFromUrl: url => ipcRenderer.invoke('daedalus:saveImageFromUrl', url),
  saveImageBuffer: (data, ext) => ipcRenderer.invoke('daedalus:saveImageBuffer', { data, ext }),
  saveClipboardImage: () => ipcRenderer.invoke('daedalus:saveClipboardImage'),
  getPathForFile: file => {
    try {
      return webUtils.getPathForFile(file) || ''
    } catch {
      return ''
    }
  },
  normalizePreviewTarget: (target, baseDir) => ipcRenderer.invoke('daedalus:normalizePreviewTarget', target, baseDir),
  watchPreviewFile: url => ipcRenderer.invoke('daedalus:watchPreviewFile', url),
  stopPreviewFileWatch: id => ipcRenderer.invoke('daedalus:stopPreviewFileWatch', id),
  setTitleBarTheme: payload => ipcRenderer.send('daedalus:titlebar-theme', payload),
  setNativeTheme: mode => ipcRenderer.send('daedalus:native-theme', mode),
  setTranslucency: payload => ipcRenderer.send('daedalus:translucency', payload),
  setPreviewShortcutActive: active => ipcRenderer.send('daedalus:previewShortcutActive', Boolean(active)),
  openExternal: url => ipcRenderer.invoke('daedalus:openExternal', url),
  fetchLinkTitle: url => ipcRenderer.invoke('daedalus:fetchLinkTitle', url),
  sanitizeWorkspaceCwd: cwd => ipcRenderer.invoke('daedalus:workspace:sanitize', cwd),
  settings: {
    getDefaultProjectDir: () => ipcRenderer.invoke('daedalus:setting:defaultProjectDir:get'),
    setDefaultProjectDir: dir => ipcRenderer.invoke('daedalus:setting:defaultProjectDir:set', dir),
    pickDefaultProjectDir: () => ipcRenderer.invoke('daedalus:setting:defaultProjectDir:pick')
  },
  revealLogs: () => ipcRenderer.invoke('daedalus:logs:reveal'),
  getRecentLogs: () => ipcRenderer.invoke('daedalus:logs:recent'),
  readDir: dirPath => ipcRenderer.invoke('daedalus:fs:readDir', dirPath),
  gitRoot: startPath => ipcRenderer.invoke('daedalus:fs:gitRoot', startPath),
  worktrees: cwds => ipcRenderer.invoke('daedalus:fs:worktrees', cwds),
  terminal: {
    dispose: id => ipcRenderer.invoke('daedalus:terminal:dispose', id),
    resize: (id, size) => ipcRenderer.invoke('daedalus:terminal:resize', id, size),
    start: options => ipcRenderer.invoke('daedalus:terminal:start', options),
    write: (id, data) => ipcRenderer.invoke('daedalus:terminal:write', id, data),
    onData: (id, callback) => {
      const channel = `daedalus:terminal:${id}:data`
      const listener = (_event, payload) => callback(payload)
      ipcRenderer.on(channel, listener)
      return () => ipcRenderer.removeListener(channel, listener)
    },
    onExit: (id, callback) => {
      const channel = `daedalus:terminal:${id}:exit`
      const listener = (_event, payload) => callback(payload)
      ipcRenderer.on(channel, listener)
      return () => ipcRenderer.removeListener(channel, listener)
    }
  },
  onClosePreviewRequested: callback => {
    const listener = () => callback()
    ipcRenderer.on('daedalus:close-preview-requested', listener)
    return () => ipcRenderer.removeListener('daedalus:close-preview-requested', listener)
  },
  onOpenUpdatesRequested: callback => {
    const listener = () => callback()
    ipcRenderer.on('daedalus:open-updates', listener)
    return () => ipcRenderer.removeListener('daedalus:open-updates', listener)
  },
  onDeepLink: callback => {
    const listener = (_event, payload) => callback(payload)
    ipcRenderer.on('daedalus:deep-link', listener)
    return () => ipcRenderer.removeListener('daedalus:deep-link', listener)
  },
  signalDeepLinkReady: () => ipcRenderer.invoke('daedalus:deep-link-ready'),
  onWindowStateChanged: callback => {
    const listener = (_event, payload) => callback(payload)
    ipcRenderer.on('daedalus:window-state-changed', listener)
    return () => ipcRenderer.removeListener('daedalus:window-state-changed', listener)
  },
  onFocusSession: callback => {
    const listener = (_event, sessionId) => callback(sessionId)
    ipcRenderer.on('daedalus:focus-session', listener)
    return () => ipcRenderer.removeListener('daedalus:focus-session', listener)
  },
  onNotificationAction: callback => {
    const listener = (_event, payload) => callback(payload)
    ipcRenderer.on('daedalus:notification-action', listener)
    return () => ipcRenderer.removeListener('daedalus:notification-action', listener)
  },
  onPreviewFileChanged: callback => {
    const listener = (_event, payload) => callback(payload)
    ipcRenderer.on('daedalus:preview-file-changed', listener)
    return () => ipcRenderer.removeListener('daedalus:preview-file-changed', listener)
  },
  onBackendExit: callback => {
    const listener = (_event, payload) => callback(payload)
    ipcRenderer.on('daedalus:backend-exit', listener)
    return () => ipcRenderer.removeListener('daedalus:backend-exit', listener)
  },
  onPowerResume: callback => {
    const listener = () => callback()
    ipcRenderer.on('daedalus:power-resume', listener)
    return () => ipcRenderer.removeListener('daedalus:power-resume', listener)
  },
  onBootProgress: callback => {
    const listener = (_event, payload) => callback(payload)
    ipcRenderer.on('daedalus:boot-progress', listener)
    return () => ipcRenderer.removeListener('daedalus:boot-progress', listener)
  },
  // First-launch bootstrap progress -- emitted by the install.ps1 stage
  // runner in main.cjs (apps/desktop/electron/bootstrap-runner.cjs).
  // Renderer's install overlay subscribes to live events and queries the
  // current snapshot via getBootstrapState() to recover after a devtools
  // reload mid-bootstrap.
  getBootstrapState: () => ipcRenderer.invoke('daedalus:bootstrap:get'),
  resetBootstrap: () => ipcRenderer.invoke('daedalus:bootstrap:reset'),
  repairBootstrap: () => ipcRenderer.invoke('daedalus:bootstrap:repair'),
  cancelBootstrap: () => ipcRenderer.invoke('daedalus:bootstrap:cancel'),
  onBootstrapEvent: callback => {
    const listener = (_event, payload) => callback(payload)
    ipcRenderer.on('daedalus:bootstrap:event', listener)
    return () => ipcRenderer.removeListener('daedalus:bootstrap:event', listener)
  },
  getVersion: () => ipcRenderer.invoke('daedalus:version'),
  uninstall: {
    summary: () => ipcRenderer.invoke('daedalus:uninstall:summary'),
    run: mode => ipcRenderer.invoke('daedalus:uninstall:run', { mode })
  },
  updates: {
    check: () => ipcRenderer.invoke('daedalus:updates:check'),
    apply: opts => ipcRenderer.invoke('daedalus:updates:apply', opts),
    getBranch: () => ipcRenderer.invoke('daedalus:updates:branch:get'),
    setBranch: name => ipcRenderer.invoke('daedalus:updates:branch:set', name),
    onProgress: callback => {
      const listener = (_event, payload) => callback(payload)
      ipcRenderer.on('daedalus:updates:progress', listener)
      return () => ipcRenderer.removeListener('daedalus:updates:progress', listener)
    }
  },
  themes: {
    fetchMarketplace: id => ipcRenderer.invoke('daedalus:vscode-theme:fetch', id),
    searchMarketplace: query => ipcRenderer.invoke('daedalus:vscode-theme:search', query)
  }
})
