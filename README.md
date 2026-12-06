# Giky DCC Studio Review

Twenty Agent Skills share a read-only production review workflow. Use them to
prepare shot briefs, compare preview revisions, plan delivery or review a
recorded media quote. The Skills work from supplied references and can be
used alongside a DCC adapter. They do not open a scene, submit a job, or make a
model call.

The saved-quote Skill includes one DCC-MCP tool, `review_saved_quote`. It
calculates a provisional total from a Giky API price row supplied by the
operator. It adds the base charge and separately recorded input-image fees
using exact decimal arithmetic. It supports USD rows priced per output or
per second. The calculation assumes the same settings and duration for every
output and does not validate current prices or account allowances.

For example, two five-second clips at 0.28 USD/second cost 2.80 USD before
input-image fees. If each clip has two inputs, one included image and a fee
of 0.012 USD per additional image, the synthetic total is 2.824 USD. Check
the selected option and current quote before spending. The tool never approves
a purchase. [Giky API catalog documentation](https://gikyapi.com/docs/)

Use the native DCC-MCP Marketplace or `dccmcp marketplace add-repo` with
the source's verified commit. See the [DCC-MCP CLI guide](https://dcc-mcp.github.io/dcc-mcp-core/guide/marketplace).
This bundle uses one release, one local trust boundary and one removal path.
The tool needs no account or Giky API key. Normal Giky API generation is
separately metered by the service and is outside the bundle.

Remove the package through the DCC-MCP Marketplace if it is no longer needed.
There are no scene changes to undo.
