import { createSlice, PayloadAction } from "@reduxjs/toolkit";

export interface SearchFilters {
  location?: string;
}

export interface SearchState {
  query: string;
  searchField: "sku" | "name" | "description";
  selectedSites: string[];
  results: any[];
  isLoading: boolean;
  error: string | null;
  executionTime: number;
}

const initialState: SearchState = {
  query: "",
  searchField: "name",
  selectedSites: [],
  results: [],
  isLoading: false,
  error: null,
  executionTime: 0,
};

export const searchSlice = createSlice({
  name: "search",
  initialState,
  reducers: {
    setQuery: (state, action: PayloadAction<string>) => {
      state.query = action.payload;
    },
    setSearchField: (
      state,
      action: PayloadAction<"sku" | "name" | "description">,
    ) => {
      state.searchField = action.payload;
    },
    setSelectedSites: (state, action: PayloadAction<string[]>) => {
      state.selectedSites = action.payload;
    },
    setResults: (state, action: PayloadAction<any[]>) => {
      state.results = action.payload;
    },
    setLoading: (state, action: PayloadAction<boolean>) => {
      state.isLoading = action.payload;
    },
    setError: (state, action: PayloadAction<string | null>) => {
      state.error = action.payload;
    },
    setSearchMetadata: (
      state,
      action: PayloadAction<{ executionTime: number }>,
    ) => {
      state.executionTime = action.payload.executionTime;
    },
    clearSearch: (state) => {
      state.query = "";
      state.results = [];
      state.error = null;
    },
  },
});

export const {
  setQuery,
  setSearchField,
  setSelectedSites,
  setResults,
  setLoading,
  setError,
  setSearchMetadata,
  clearSearch,
} = searchSlice.actions;

export default searchSlice.reducer;
