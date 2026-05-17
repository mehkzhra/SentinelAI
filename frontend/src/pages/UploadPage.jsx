import { useState } from 'react';
import api from '../services/api';
import { useNavigate } from 'react-router-dom';

export default function UploadPage() {
  const [file, setFile] = useState(null);
  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();
    const formData = new FormData();
    formData.append('file', file);
    try {
      const response = await api.post('/detect-threat', formData);
      localStorage.setItem('lastDetection', JSON.stringify(response.data));
      navigate('/dashboard');
    } catch (error) {
      alert('Upload failed');
    }
  };

  return (
    <div className="flex justify-center items-center h-screen">
      <form onSubmit={handleSubmit} className="p-6 bg-gray-100 shadow-md rounded-md">
        <h2 className="text-xl mb-4">Upload Image</h2>
        <input
          type="file"
          accept="image/*"
          onChange={(e) => setFile(e.target.files[0])}
          className="mb-4"
          required
        />
        <button type="submit" className="w-full bg-green-500 text-white p-2 rounded">
          Analyze Image
        </button>
      </form>
    </div>
  );
}