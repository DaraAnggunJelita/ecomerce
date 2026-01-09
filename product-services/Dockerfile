# gunakan image node js 
FROM node:18-alpine

# set working directory
WORKDIR /app    

# copy file json ke dalam container
COPY package*.json ./

# install dependencies
RUN npm install

# copy semua file ke dalam container
COPY . .

# expose port agar bisa diakses diluar container
EXPOSE 3000

# jalankan aplikasi
CMD ["npm", "start"]
