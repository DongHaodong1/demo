import requests
class Send_request:
    def send_request_api(self, method, url, headers=None, params=None, data=None, json=None, cookies=None, auth=None,
                         timeout=None, stream=None, verify=None, proxies=None, allow_redirects=None, files=None,
                         hooks=None):
        method = method.lower()

        r = requests.request(
            method=method,
            url=url,
            headers=headers,
            params=params,
            data=data,
            json=json,
            cookies=cookies,
            auth=auth,
            timeout=timeout,
            stream=stream,
            verify=verify,
            proxies=proxies,
            allow_redirects=allow_redirects,
            files=files,
            hooks=hooks
        )
        return r