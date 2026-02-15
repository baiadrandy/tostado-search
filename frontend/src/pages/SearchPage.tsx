/**
 * SEARCH PAGE COMPONENT
 *
 * This is the main page where users search for devices.
 *
 * What it does:
 * 1. Provides a search interface (input field, filters, buttons)
 * 2. Handles user input (typing, clicking search, changing filters)
 * 3. Calls the backend API to search
 * 4. Displays results (or error messages)
 * 5. Manages loading state (shows spinner while searching)
 *
 * How it works:
 * - Uses Redux to manage state (search query, results, etc.)
 * - Fetches from backend API using searchAPI service
 * - Material-UI components for beautiful UI
 * - React hooks for component logic
 */

import React from "react";
import { useDispatch, useSelector } from "react-redux";
import {
  setQuery,
  setSearchField,
  setSelectedSites,
  setResults,
  setLoading,
  setError,
  setSearchMetadata,
  clearSearch,
} from "../state/slices/searchSlice";
import { RootState } from "../state/store";
import { searchAPI } from "../services/api";
import {
  Box,
  Button,
  TextField,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Paper,
  CircularProgress,
  Alert,
  Typography,
  Grid,
  Chip,
  Stack,
} from "@mui/material";

interface SearchPageProps {}

/**
 * SearchPage Component
 *
 * A React functional component that displays the search interface
 * and handles the device search workflow.
 *
 * React.FC<SearchPageProps> means:
 * - "FC" = Functional Component
 * - SearchPageProps = Interface defining component props (none in this case)
 */
const SearchPage: React.FC<SearchPageProps> = () => {
  // === REDUX STATE MANAGEMENT ===
  // dispatch: Function to send actions to Redux store
  // search: Current state object containing query, results, etc.
  const dispatch = useDispatch();
  const search = useSelector((state: RootState) => state.search);

  // ============================================================================
  // EVENT HANDLERS - Functions that run when user interacts with the page
  // ============================================================================

  /**
   * When user types in the search input field
   * Updates the Redux store with the new query text
   */
  const handleQueryChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    dispatch(setQuery(e.target.value));
  };

  /**
   * When user changes the search field dropdown
   * (e.g., switch from searching by name to searching by SKU)
   */
  const handleSearchFieldChange = (e: any) => {
    dispatch(setSearchField(e.target.value));
  };

  /**
   * When user selects/deselects sites to search
   * Updates which inventory systems to query (JIRA, Airtable, or both)
   */
  const handleSitesChange = (e: any) => {
    const selectedSites = e.target.value as string[];
    dispatch(setSelectedSites(selectedSites));
  };

  /**
   * When user clicks the Search button
   * 1. Validates that search text is not empty
   * 2. Sets loading state (shows spinner)
   * 3. Calls backend API with search parameters
   * 4. Stores results in Redux
   * 5. Handles errors gracefully
   */
  const handleSearch = async () => {
    // Validate: Don't search with empty query
    if (!search.query.trim()) {
      dispatch(setError("Please enter a search term"));
      return;
    }

    // Set UI state to show loading spinner
    dispatch(setLoading(true));
    dispatch(setError(null));

    try {
      // Call backend API to perform search
      // This sends a request to: POST /api/v1/search
      const response = await searchAPI.search({
        query: {
          text: search.query, // What to search for
          field: search.searchField, // Which field (sku, name, description)
          filters: null, // Optional filters (currently unused)
        },
        sites: search.selectedSites.length > 0 ? search.selectedSites : [], // Which sites to search
        sort_by: "relevance", // Sort order
        limit: 50, // Max results to return
        offset: 0, // Pagination offset
      });

      // Store the results in Redux state
      dispatch(setResults(response.results || []));
      // Store performance metrics
      dispatch(
        setSearchMetadata({
          executionTime: response.execution_time_ms,
        }),
      );
    } catch (err: any) {
      // If search fails, show error message to user
      dispatch(
        setError(
          err.response?.data?.detail || "Search failed. Please try again.",
        ),
      );
    } finally {
      // Always stop showing loading spinner
      dispatch(setLoading(false));
    }
  };

  /**
   * When user clicks Clear button
   * Resets all search state back to defaults
   */
  const handleClear = () => {
    dispatch(clearSearch());
  };

  /**
   * When user presses a key in the search input
   * Allows searching by pressing Enter key
   */
  const handleKeyPress = (e: React.KeyboardEvent<HTMLInputElement>) => {
    if (e.key === "Enter") {
      handleSearch();
    }
  };

  return (
    <Box sx={{ p: 3 }} className="bg-grid">
      <Box className="container stack">
        <Box>
          <Typography variant="h4" gutterBottom className="glow">
            Device Search
          </Typography>
          <Typography variant="body2" color="textSecondary" sx={{ mb: 3 }}>
            Search for devices across all locations and inventory systems
          </Typography>
        </Box>

        <hr className="hr" />

        <Paper className="card" sx={{ mb: 3 }}>
          <Grid container spacing={2} sx={{ alignItems: "flex-start" }}>
            <Grid item xs={12} sm={5} sx={{ mt: 1 }}>
              <TextField
                fullWidth
                label="Search Devices"
                placeholder="e.g., iPhone, Pixel, MacBook"
                value={search.query}
                onChange={handleQueryChange}
                onKeyPress={handleKeyPress}
                disabled={search.isLoading}
                variant="outlined"
                className="input"
              />
              <Typography
                variant="caption"
                color="textSecondary"
                sx={{ mt: 1, display: "block" }}
              >
                Enter search term
              </Typography>
            </Grid>

            <Grid item xs={12} sm={3} sx={{ mt: 1 }}>
              <FormControl fullWidth>
                <InputLabel>Search Field</InputLabel>
                <Select
                  value={search.searchField}
                  onChange={handleSearchFieldChange}
                  label="Search Field"
                  disabled={search.isLoading}
                  className="select"
                >
                  <MenuItem value="sku">SKU</MenuItem>
                  <MenuItem value="name">Device Name</MenuItem>
                  <MenuItem value="description">Description</MenuItem>
                </Select>
              </FormControl>
              <Typography
                variant="caption"
                color="textSecondary"
                sx={{ mt: 1, display: "block" }}
              >
                Field to search in
              </Typography>
            </Grid>

            <Grid item xs={12} sm={4} sx={{ mt: 1 }}>
              <FormControl fullWidth>
                <InputLabel>Sites</InputLabel>
                <Select
                  multiple
                  value={search.selectedSites}
                  onChange={handleSitesChange}
                  label="Sites"
                  disabled={search.isLoading}
                  className="select"
                >
                  <MenuItem value="jira">JIRA</MenuItem>
                  <MenuItem value="airtable">Airtable</MenuItem>
                </Select>
              </FormControl>
              <Typography
                variant="caption"
                color="textSecondary"
                sx={{ mt: 1, display: "block" }}
              >
                {search.selectedSites.length === 0
                  ? "All sites"
                  : `${search.selectedSites.length} site(s)`}
              </Typography>
            </Grid>
          </Grid>

          <Box sx={{ display: "flex", gap: 1, mt: 3 }}>
            <Button
              className="button"
              onClick={handleSearch}
              disabled={search.isLoading}
              sx={{
                background:
                  "linear-gradient(180deg, rgba(0,229,255,.18), rgba(0,229,255,.05))",
                border: "1px solid rgba(0,229,255,.35)",
                color: "var(--text)",
                fontWeight: 650,
                padding: "0.75rem 1.05rem",
                borderRadius: "999px",
                "&:hover": {
                  borderColor: "rgba(0,229,255,.60)",
                  boxShadow: "0 12px 38px rgba(0,229,255,.18)",
                },
              }}
            >
              {search.isLoading ? <CircularProgress size={20} /> : "Search"}
            </Button>

            <Button
              className="button button--ghost"
              onClick={handleClear}
              disabled={search.isLoading}
              sx={{
                border: "1px solid rgba(0,229,255,.28)",
                color: "var(--text)",
                fontWeight: 650,
                padding: "0.75rem 1.05rem",
                borderRadius: "999px",
                "&:hover": {
                  background: "rgba(0,229,255,.08)",
                },
              }}
            >
              Clear
            </Button>
          </Box>
        </Paper>

        {search.error && (
          <Alert severity="error" sx={{ mb: 2 }}>
            {search.error}
          </Alert>
        )}

        {search.results.length > 0 && (
          <Paper className="card" sx={{ p: 3 }}>
            <Box
              sx={{
                display: "flex",
                justifyContent: "space-between",
                alignItems: "center",
                mb: 2,
              }}
            >
              <Typography variant="h6" className="glow">
                Found {search.results.length} device
                {search.results.length !== 1 ? "s" : ""}
              </Typography>
              <Box>
                <Typography variant="caption" color="textSecondary">
                  Execution time: {search.executionTime}ms
                </Typography>
              </Box>
            </Box>

            <Box>
              {search.results.map((result: any, idx: number) => (
                <Paper
                  key={idx}
                  className="card"
                  sx={{
                    mb: 2,
                    p: 2,
                    borderRadius: 1,
                  }}
                >
                  <Box
                    sx={{
                      display: "flex",
                      justifyContent: "space-between",
                      alignItems: "start",
                      mb: 1,
                    }}
                  >
                    <Box>
                      <Typography variant="h6" sx={{ fontWeight: "bold" }}>
                        {result.name || result.sku}
                      </Typography>
                      <Typography variant="body2" color="textSecondary">
                        SKU: {result.sku}
                      </Typography>
                    </Box>
                    <Box sx={{ display: "flex", gap: 1 }}>
                      <Chip
                        label={`${result.total_devices} device${result.total_devices !== 1 ? "s" : ""}`}
                        size="small"
                        sx={{
                          background: "rgba(0,229,255,.18)",
                          color: "var(--cyan)",
                          fontWeight: 600,
                        }}
                      />
                      <Chip
                        label={`${result.available_count} available`}
                        size="small"
                        sx={{
                          background: "rgba(76,175,80,.18)",
                          color: "#4caf50",
                          fontWeight: 600,
                        }}
                      />
                      <Chip
                        label={`${result.assigned_count} assigned`}
                        size="small"
                        sx={{
                          background: "rgba(255,152,0,.18)",
                          color: "#ff9800",
                          fontWeight: 600,
                        }}
                      />
                    </Box>
                  </Box>

                  {result.description && (
                    <Typography variant="body2" sx={{ mb: 1 }}>
                      {result.description}
                    </Typography>
                  )}

                  <Typography
                    variant="subtitle2"
                    sx={{ fontWeight: "bold", mt: 2, mb: 1 }}
                  >
                    Device Units:
                  </Typography>

                  <Stack spacing={1}>
                    {result.matches.map((match: any, midx: number) => (
                      <Box
                        key={midx}
                        sx={{
                          p: 1.5,
                          background:
                            "linear-gradient(180deg, rgba(0,229,255,.08), rgba(0,229,255,.02))",
                          border: "1px solid rgba(0,229,255,.18)",
                          borderRadius: 0.5,
                        }}
                      >
                        <Grid container spacing={2}>
                          <Grid item xs={12} sm={2}>
                            <Box>
                              <Typography
                                variant="caption"
                                color="textSecondary"
                              >
                                Device ID
                              </Typography>
                              <Typography
                                variant="body2"
                                sx={{ fontWeight: "bold" }}
                              >
                                {match.device_id}
                              </Typography>
                            </Box>
                          </Grid>
                          <Grid item xs={12} sm={2}>
                            <Box>
                              <Typography
                                variant="caption"
                                color="textSecondary"
                              >
                                Site
                              </Typography>
                              <Typography
                                variant="body2"
                                sx={{ fontWeight: "bold" }}
                              >
                                {match.site_id.toUpperCase()}
                              </Typography>
                            </Box>
                          </Grid>
                          <Grid item xs={12} sm={2}>
                            <Box>
                              <Typography
                                variant="caption"
                                color="textSecondary"
                              >
                                Location
                              </Typography>
                              <Typography variant="body2">
                                {match.location}
                              </Typography>
                            </Box>
                          </Grid>
                          <Grid item xs={12} sm={3}>
                            <Box>
                              <Typography
                                variant="caption"
                                color="textSecondary"
                              >
                                Assigned to
                              </Typography>
                              <Typography variant="body2">
                                {match.assigned_to || "—"}
                              </Typography>
                            </Box>
                          </Grid>
                          <Grid item xs={12} sm={3}>
                            <Box>
                              <Typography
                                variant="caption"
                                color="textSecondary"
                              >
                                Status
                              </Typography>
                              <Chip
                                label={
                                  match.status === "available"
                                    ? "Available"
                                    : "Assigned"
                                }
                                size="small"
                                variant="outlined"
                                color={
                                  match.status === "available"
                                    ? "success"
                                    : "warning"
                                }
                              />
                            </Box>
                          </Grid>
                        </Grid>
                      </Box>
                    ))}
                  </Stack>
                </Paper>
              ))}
            </Box>
          </Paper>
        )}

        {!search.isLoading && search.results.length === 0 && search.query && (
          <Paper className="card" sx={{ p: 3, textAlign: "center" }}>
            <Typography variant="body1" color="textSecondary">
              No devices found matching "{search.query}"
            </Typography>
            <Typography variant="caption" color="textSecondary">
              Try searching for different keywords
            </Typography>
          </Paper>
        )}
      </Box>
    </Box>
  );
};

export default SearchPage;
