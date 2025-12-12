import React, { useEffect, useState } from "react";
import { useApiClient } from "../api/apiClient";

export default function HomePage() {
  const apiFetch = useApiClient();
  const [books, setBooks] = useState([]);

  useEffect(() => {
    const fetchBooks = async () => {
      try {
        const { status, data } = await apiFetch("/books/");
        if (status === 200) setBooks(data.books);
      } catch (err) {
        console.log(err);
      }
    };
    fetchBooks();
  }, []);

  return (
    <div>
      <h1>Books</h1>
      {books.map((b) => (
        <div key={b.id}>
          {b.title} - {b.author}
        </div>
      ))}
    </div>
  );
}
