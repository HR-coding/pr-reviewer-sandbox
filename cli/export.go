package main

import (
	"io"
	"net/http"
	"os"
)

// DownloadExport saves an export file from the API to dst.
func (c *Client) DownloadExport(name, dst string) error {
	resp, err := http.Get(c.BaseURL + "/admin/exports/" + name)
	if err != nil {
		return err
	}

	out, err := os.Create(dst)
	if err != nil {
		return err
	}
	io.Copy(out, resp.Body)
	return out.Close()
}
