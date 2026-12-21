(function initializeEimsApi(global) {
  async function request(path, options = {}) {
    const response = await fetch(path, {
      ...options,
      credentials: 'same-origin',
    });

    if (!response.ok) {
      let data = {};
      try {
        data = await response.json();
      } catch {
        data = {};
      }

      const errorPayload = data.error || {};
      const details = errorPayload.details || data.detail;
      const message = errorPayload.message || (
        Array.isArray(details)
          ? details.map(issue => issue.message || issue.msg).join(', ')
          : details
      );
      const error = new Error(
        typeof message === 'string' && message
          ? message
          : `HTTP ${response.status}`
      );
      error.status = response.status;
      error.code = errorPayload.code;
      error.details = Array.isArray(details) ? details : [];
      throw error;
    }

    if (response.status === 204) return null;
    return response.json();
  }

  global.EimsApi = { request };
})(window);
