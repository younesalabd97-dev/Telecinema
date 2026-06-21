import type { QueryKey, UseMutationOptions, UseMutationResult, UseQueryOptions, UseQueryResult } from '@tanstack/react-query';
import type { AppConfig, ErrorResponse, HealthStatus, Room, RoomInput, TelegramAuthInput, TelegramUser, TelegramWebappInput } from './api.schemas';
import { customFetch } from '../custom-fetch';
import type { ErrorType, BodyType } from '../custom-fetch';
type AwaitedInput<T> = PromiseLike<T> | T;
type Awaited<O> = O extends AwaitedInput<infer T> ? T : never;
type SecondParameter<T extends (...args: never) => unknown> = Parameters<T>[1];
export declare const getHealthCheckUrl: () => string;
/**
 * @summary Health check
 */
export declare const healthCheck: (options?: RequestInit) => Promise<HealthStatus>;
export declare const getHealthCheckQueryKey: () => readonly ["/api/healthz"];
export declare const getHealthCheckQueryOptions: <TData = Awaited<ReturnType<typeof healthCheck>>, TError = ErrorType<unknown>>(options?: {
    query?: UseQueryOptions<Awaited<ReturnType<typeof healthCheck>>, TError, TData>;
    request?: SecondParameter<typeof customFetch>;
}) => UseQueryOptions<Awaited<ReturnType<typeof healthCheck>>, TError, TData> & {
    queryKey: QueryKey;
};
export type HealthCheckQueryResult = NonNullable<Awaited<ReturnType<typeof healthCheck>>>;
export type HealthCheckQueryError = ErrorType<unknown>;
/**
 * @summary Health check
 */
export declare function useHealthCheck<TData = Awaited<ReturnType<typeof healthCheck>>, TError = ErrorType<unknown>>(options?: {
    query?: UseQueryOptions<Awaited<ReturnType<typeof healthCheck>>, TError, TData>;
    request?: SecondParameter<typeof customFetch>;
}): UseQueryResult<TData, TError> & {
    queryKey: QueryKey;
};
export declare const getGetConfigUrl: () => string;
/**
 * @summary Get app configuration (bot username, etc.)
 */
export declare const getConfig: (options?: RequestInit) => Promise<AppConfig>;
export declare const getGetConfigQueryKey: () => readonly ["/api/config"];
export declare const getGetConfigQueryOptions: <TData = Awaited<ReturnType<typeof getConfig>>, TError = ErrorType<unknown>>(options?: {
    query?: UseQueryOptions<Awaited<ReturnType<typeof getConfig>>, TError, TData>;
    request?: SecondParameter<typeof customFetch>;
}) => UseQueryOptions<Awaited<ReturnType<typeof getConfig>>, TError, TData> & {
    queryKey: QueryKey;
};
export type GetConfigQueryResult = NonNullable<Awaited<ReturnType<typeof getConfig>>>;
export type GetConfigQueryError = ErrorType<unknown>;
/**
 * @summary Get app configuration (bot username, etc.)
 */
export declare function useGetConfig<TData = Awaited<ReturnType<typeof getConfig>>, TError = ErrorType<unknown>>(options?: {
    query?: UseQueryOptions<Awaited<ReturnType<typeof getConfig>>, TError, TData>;
    request?: SecondParameter<typeof customFetch>;
}): UseQueryResult<TData, TError> & {
    queryKey: QueryKey;
};
export declare const getVerifyTelegramWebappUrl: () => string;
/**
 * @summary Verify Telegram Mini App initData
 */
export declare const verifyTelegramWebapp: (telegramWebappInput: TelegramWebappInput, options?: RequestInit) => Promise<TelegramUser>;
export declare const getVerifyTelegramWebappMutationOptions: <TError = ErrorType<ErrorResponse>, TContext = unknown>(options?: {
    mutation?: UseMutationOptions<Awaited<ReturnType<typeof verifyTelegramWebapp>>, TError, {
        data: BodyType<TelegramWebappInput>;
    }, TContext>;
    request?: SecondParameter<typeof customFetch>;
}) => UseMutationOptions<Awaited<ReturnType<typeof verifyTelegramWebapp>>, TError, {
    data: BodyType<TelegramWebappInput>;
}, TContext>;
export type VerifyTelegramWebappMutationResult = NonNullable<Awaited<ReturnType<typeof verifyTelegramWebapp>>>;
export type VerifyTelegramWebappMutationBody = BodyType<TelegramWebappInput>;
export type VerifyTelegramWebappMutationError = ErrorType<ErrorResponse>;
/**
* @summary Verify Telegram Mini App initData
*/
export declare const useVerifyTelegramWebapp: <TError = ErrorType<ErrorResponse>, TContext = unknown>(options?: {
    mutation?: UseMutationOptions<Awaited<ReturnType<typeof verifyTelegramWebapp>>, TError, {
        data: BodyType<TelegramWebappInput>;
    }, TContext>;
    request?: SecondParameter<typeof customFetch>;
}) => UseMutationResult<Awaited<ReturnType<typeof verifyTelegramWebapp>>, TError, {
    data: BodyType<TelegramWebappInput>;
}, TContext>;
export declare const getVerifyTelegramLoginUrl: () => string;
/**
 * @summary Verify Telegram Login Widget callback data
 */
export declare const verifyTelegramLogin: (telegramAuthInput: TelegramAuthInput, options?: RequestInit) => Promise<TelegramUser>;
export declare const getVerifyTelegramLoginMutationOptions: <TError = ErrorType<ErrorResponse>, TContext = unknown>(options?: {
    mutation?: UseMutationOptions<Awaited<ReturnType<typeof verifyTelegramLogin>>, TError, {
        data: BodyType<TelegramAuthInput>;
    }, TContext>;
    request?: SecondParameter<typeof customFetch>;
}) => UseMutationOptions<Awaited<ReturnType<typeof verifyTelegramLogin>>, TError, {
    data: BodyType<TelegramAuthInput>;
}, TContext>;
export type VerifyTelegramLoginMutationResult = NonNullable<Awaited<ReturnType<typeof verifyTelegramLogin>>>;
export type VerifyTelegramLoginMutationBody = BodyType<TelegramAuthInput>;
export type VerifyTelegramLoginMutationError = ErrorType<ErrorResponse>;
/**
* @summary Verify Telegram Login Widget callback data
*/
export declare const useVerifyTelegramLogin: <TError = ErrorType<ErrorResponse>, TContext = unknown>(options?: {
    mutation?: UseMutationOptions<Awaited<ReturnType<typeof verifyTelegramLogin>>, TError, {
        data: BodyType<TelegramAuthInput>;
    }, TContext>;
    request?: SecondParameter<typeof customFetch>;
}) => UseMutationResult<Awaited<ReturnType<typeof verifyTelegramLogin>>, TError, {
    data: BodyType<TelegramAuthInput>;
}, TContext>;
export declare const getListRoomsUrl: () => string;
/**
 * @summary List all active rooms
 */
export declare const listRooms: (options?: RequestInit) => Promise<Room[]>;
export declare const getListRoomsQueryKey: () => readonly ["/api/rooms"];
export declare const getListRoomsQueryOptions: <TData = Awaited<ReturnType<typeof listRooms>>, TError = ErrorType<unknown>>(options?: {
    query?: UseQueryOptions<Awaited<ReturnType<typeof listRooms>>, TError, TData>;
    request?: SecondParameter<typeof customFetch>;
}) => UseQueryOptions<Awaited<ReturnType<typeof listRooms>>, TError, TData> & {
    queryKey: QueryKey;
};
export type ListRoomsQueryResult = NonNullable<Awaited<ReturnType<typeof listRooms>>>;
export type ListRoomsQueryError = ErrorType<unknown>;
/**
 * @summary List all active rooms
 */
export declare function useListRooms<TData = Awaited<ReturnType<typeof listRooms>>, TError = ErrorType<unknown>>(options?: {
    query?: UseQueryOptions<Awaited<ReturnType<typeof listRooms>>, TError, TData>;
    request?: SecondParameter<typeof customFetch>;
}): UseQueryResult<TData, TError> & {
    queryKey: QueryKey;
};
export declare const getCreateRoomUrl: () => string;
/**
 * @summary Create a new watch room
 */
export declare const createRoom: (roomInput: RoomInput, options?: RequestInit) => Promise<Room>;
export declare const getCreateRoomMutationOptions: <TError = ErrorType<ErrorResponse>, TContext = unknown>(options?: {
    mutation?: UseMutationOptions<Awaited<ReturnType<typeof createRoom>>, TError, {
        data: BodyType<RoomInput>;
    }, TContext>;
    request?: SecondParameter<typeof customFetch>;
}) => UseMutationOptions<Awaited<ReturnType<typeof createRoom>>, TError, {
    data: BodyType<RoomInput>;
}, TContext>;
export type CreateRoomMutationResult = NonNullable<Awaited<ReturnType<typeof createRoom>>>;
export type CreateRoomMutationBody = BodyType<RoomInput>;
export type CreateRoomMutationError = ErrorType<ErrorResponse>;
/**
* @summary Create a new watch room
*/
export declare const useCreateRoom: <TError = ErrorType<ErrorResponse>, TContext = unknown>(options?: {
    mutation?: UseMutationOptions<Awaited<ReturnType<typeof createRoom>>, TError, {
        data: BodyType<RoomInput>;
    }, TContext>;
    request?: SecondParameter<typeof customFetch>;
}) => UseMutationResult<Awaited<ReturnType<typeof createRoom>>, TError, {
    data: BodyType<RoomInput>;
}, TContext>;
export declare const getGetRoomUrl: (roomId: string) => string;
/**
 * @summary Get room state
 */
export declare const getRoom: (roomId: string, options?: RequestInit) => Promise<Room>;
export declare const getGetRoomQueryKey: (roomId: string) => readonly [`/api/rooms/${string}`];
export declare const getGetRoomQueryOptions: <TData = Awaited<ReturnType<typeof getRoom>>, TError = ErrorType<ErrorResponse>>(roomId: string, options?: {
    query?: UseQueryOptions<Awaited<ReturnType<typeof getRoom>>, TError, TData>;
    request?: SecondParameter<typeof customFetch>;
}) => UseQueryOptions<Awaited<ReturnType<typeof getRoom>>, TError, TData> & {
    queryKey: QueryKey;
};
export type GetRoomQueryResult = NonNullable<Awaited<ReturnType<typeof getRoom>>>;
export type GetRoomQueryError = ErrorType<ErrorResponse>;
/**
 * @summary Get room state
 */
export declare function useGetRoom<TData = Awaited<ReturnType<typeof getRoom>>, TError = ErrorType<ErrorResponse>>(roomId: string, options?: {
    query?: UseQueryOptions<Awaited<ReturnType<typeof getRoom>>, TError, TData>;
    request?: SecondParameter<typeof customFetch>;
}): UseQueryResult<TData, TError> & {
    queryKey: QueryKey;
};
export {};
//# sourceMappingURL=api.d.ts.map